"""One reading of each charter for summaries, places, issuer, act, prices and citations.

    python pipeline/reading.py prepare DIR --volume 10     batches for the charter-reader agents
    python pipeline/reading.py collect DIR                 stores summaries, places and categories
    python pipeline/reading.py prepare DIR --sample 50     a test set from charters already done
    python pipeline/reading.py compare DIR                 how far a test reading agrees with the database

DIR is a temporary folder outside the repository. The readers' instructions are in
.claude/agents/charter-reader.md. Prices and cited documents are not stored automatically: collect
writes them to DIR/to_check.json. Charters printed without a text are not given to the readers: prepare
lists them in DIR/no_text.txt. Never run collect on a test set.
"""
import argparse
import collections
import json
import sys
from pathlib import Path

import mentions
import summaries
from batches import split
from manual import Table

ISSUERS = ("Ban or magnate", "Bishop or archbishop", "Chapter", "County or court official", "King or queen",
           "Monastery or friars", "Pope or papal legate", "Private persons", "Town or commune", "unclassified")
ACTIONS = ("Agreement or oath", "Appointment or election", "Boundaries or possession",
           "Confirmation or transcript", "Council decision", "Debt or payment", "Dispute or settlement",
           "Donation or grant", "Exchange or division", "Family, dowry or will", "Lease or pledge",
           "Letter, report or note", "Order or mandate", "Privilege or permission", "Sale or purchase")


def prepare(folder, volume, sample):
    con = summaries.database()
    old = {} if sample else mentions.listed()          # a test reader must not see our identifications
    names = dict(con.execute("SELECT place_id, name FROM place"))
    newer = {r[0] for r in con.execute("SELECT document_id FROM edition_text")}
    script = Table("non_latin")
    script = {r["id"]: r["note"] for r in map(script.row, script.records) if r}
    texts = summaries.texts(con)
    keys = [k for k in texts if k not in newer and (not volume or int(k[4:6]) == volume)]
    without = [k for k in keys if not texts[k].strip()]
    keys = [k for k in keys if texts[k].strip()]
    if sample:
        keys = [k for k in keys if k not in script]
        keys = [keys[int(i * len(keys) / sample)] for i in range(sample)]
    todo, by_hand = [], []
    for key in keys + (without if not sample else []):
        note, foot, date_line = con.execute(
            "SELECT source_note, footnotes, date_text FROM document WHERE document_id=?", (key,)).fetchone()
        regest = con.execute("SELECT body FROM text WHERE document_id=? AND kind='regest_hr'", (key,)).fetchone()
        block = [f"=== {key}", summaries.wrap("SOURCE NOTE", note)]
        if foot:
            block.append(summaries.wrap("EDITOR'S FOOTNOTES", foot))
        if key in script:
            block.append(f"WARNING: {script[key]}")
        block.append(summaries.wrap("TEXT", texts[key]))
        block += [f"LISTED {n}: {r['as_printed']} [{r['role']}] = {names.get(r['place_id'], 'not identified')}"
                  for n, r in enumerate(old.get(key, []), 1)]
        editor = "\n".join([f"=== {key}", summaries.wrap("DATE LINE", date_line),
                            summaries.wrap("EDITOR'S SUMMARY", (regest or [""])[0])])
        if key in without:
            by_hand.append("\n".join([editor, *block[1:]]) + "\n\n")
        else:
            todo.append(("\n".join(block) + "\n\n", editor + "\n\n"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "old.json").write_text(json.dumps(old, ensure_ascii=False), encoding="utf-8")
    if sample:
        (folder / "TEST").write_text("a test set: compare, never collect\n", encoding="utf-8")
    for number, batch, parts in split(todo, lambda item: len(item[0])):
        for letter, part in parts:
            (folder / f"text_{number:02d}{letter}.txt").write_text("".join(i[0] for i in part), encoding="utf-8")
            (folder / f"editor_{number:02d}{letter}.txt").write_text("".join(i[1] for i in part), encoding="utf-8")
        print(f"batch {number:02d}: {len(batch)} charters, parts {''.join(p[0] for p in parts)}, "
              f"{sum(len(i[0]) + len(i[1]) for i in batch) // 1000}k characters")
    if by_hand:
        (folder / "no_text.txt").write_text("".join(by_hand), encoding="utf-8")
        print(f"{len(by_hand)} charters printed without a text, summaries by hand from the editor's: {folder / 'no_text.txt'}")
    skipped = sorted(k for k in newer if not volume or int(k[4:6]) == volume)
    print(f"{len(todo)} charters; from newer editions, to do by hand: {skipped}")


def answers(folder):
    found = {}
    for path in sorted(folder.glob("out_*.json")):
        found.update(json.loads(path.read_text(encoding="utf-8")))
    return found


def collect(folder):
    if (folder / "TEST").exists():
        raise SystemExit("this is a test set: use compare")
    for path in folder.glob("out_*.json"):             # the summary collector wants the English by itself
        part = json.loads(path.read_text(encoding="utf-8"))
        (folder / path.name.replace("out_", "en_")).write_text(
            json.dumps({k: {"en": v.get("en", "")} for k, v in part.items()}, ensure_ascii=False), encoding="utf-8")
    summaries.collect(folder)
    mentions.collect(folder)
    con = summaries.database()
    now = {(d, k): v for d, k, v in con.execute("SELECT document_id, kind, value FROM classification")}
    overrides = Table("classification_overrides")
    changed, refused, check = collections.Counter(), [], {}
    for key, a in answers(folder).items():
        for kind, allowed in (("issuer", ISSUERS), ("action", ACTIONS)):
            value = a.get(kind)
            if value not in allowed:
                refused.append((key, kind, value))
            elif value != now.get((key, kind)) and value != "unclassified":
                overrides.upsert({"id": key, "kind": kind, "value": value, "method": "machine"}, ["id", "kind"])
                changed[kind] += 1
        if a.get("prices") or a.get("cites"):
            check[key] = {"prices": a.get("prices", []), "cites": a.get("cites", [])}
    overrides.save()
    (folder / "to_check.json").write_text(json.dumps(check, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"categories changed from the rules: {dict(changed)}; not a listed value: {refused}")
    print(f"{len(check)} charters with sums or cited documents to check: {folder / 'to_check.json'}")


def compare(folder):
    con = summaries.database()
    read = answers(folder)
    asked = [line[4:] for p in sorted(folder.glob("text_*.txt"))
             for line in p.read_text(encoding="utf-8").splitlines() if line.startswith("=== ")]
    english = {}
    for path in folder.glob("hr_*.json"):
        english.update(json.loads(path.read_text(encoding="utf-8")))
    now = {(d, k): v for d, k, v in con.execute("SELECT document_id, kind, value FROM classification")}
    total = collections.Counter()
    sheet = []
    for key in asked:
        a = read.get(key)
        if a is None:
            total["not read"] += 1
            continue
        text = " ".join(summaries.texts(con)[key].split())
        ours = [q for q, in con.execute(
            "SELECT as_printed FROM place_mention WHERE document_id=? AND source='text'", (key,))]
        theirs = [" ".join(p.get("q", "").split()) for p in a.get("places", [])]
        same = lambda x, ys: any(x in y or y in x for y in ys if y)
        total["charters"] += 1
        total["issuer agrees"] += a.get("issuer") == now.get((key, "issuer"))
        total["action agrees"] += a.get("action") == now.get((key, "action"))
        total["our places"] += len(ours)
        total["our places also found"] += sum(same(q, theirs) for q in ours)
        total["reader's places"] += len(theirs)
        total["reader's places we have"] += sum(same(q, ours) for q in theirs if q)
        total["reader's quotations not in the text"] += sum(q not in text for q in theirs)
        mine = con.execute("SELECT body FROM text WHERE document_id=? AND kind='summary_en'", (key,)).fetchone()
        sheet.append(f"=== {key}\nOURS:   {(mine or [''])[0]}\nREADER: {english.get(key, {}).get('en') or a.get('en')}\n"
                     f"issuer {now.get((key, 'issuer'))} / {a.get('issuer')}; "
                     f"action {now.get((key, 'action'))} / {a.get('action')}\n"
                     f"places only ours: {[q for q in ours if not same(q, theirs)]}; "
                     f"only reader: {[q for q in theirs if not same(q, ours)]}\n")
    (folder / "side_by_side.txt").write_text("\n".join(sheet), encoding="utf-8")
    for name, number in total.items():
        print(f"{name}: {number}")
    print(f"summaries to read by eye: {folder / 'side_by_side.txt'}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("prepare", "collect", "compare"))
    p.add_argument("folder", type=Path)
    p.add_argument("--volume", type=int)
    p.add_argument("--sample", type=int)
    a = p.parse_args()
    if a.command == "prepare":
        if not (a.volume or a.sample):
            raise SystemExit("give --volume NN or --sample N")
        prepare(a.folder, a.volume, a.sample)
    else:
        {"collect": collect, "compare": compare}[a.command](a.folder)


if __name__ == "__main__":
    main()
