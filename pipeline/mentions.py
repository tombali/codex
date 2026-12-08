"""Places named in the charter texts (instructions for the readers: docs/place_mentions.md).

    python pipeline/mentions.py prepare DIR [--volume NN]   batches for the readers
    python pipeline/mentions.py collect DIR                 puts their files into data/manual/place_mentions.csv

DIR is a temporary folder outside the repository. A row's source is "text" (as_printed quotes the
charter) or "regest" (it quotes the editor's summary: kept where the text does not show the name).
Identifications already made are carried over. A name is otherwise linked only to a place that is
already in the database; new places need coordinates and are added by hand to places.csv.
"""
import csv
import json
import re
import sys
import textwrap
import unicodedata
from collections import Counter
from pathlib import Path

from summaries import BATCH, PART, MANUAL, database, texts

OUT = MANUAL / "place_mentions.csv"
COLUMNS = ["document_id", "as_printed", "role", "place_id", "certainty", "note", "source"]
ROLES = {"p": "property", "o": "origin"}
ALIASES = {"venezia": "Venice", "gradec": "Zagreb"}          # other names of places already listed


def listed():
    found = {}
    with OUT.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            r.setdefault("source", "regest")
            found.setdefault(r["document_id"], []).append(r)
    return found


def prepare(folder, volume=None):
    con = database()
    old = listed()
    names = dict(con.execute("SELECT place_id, name FROM place"))
    todo = []
    for key, text in texts(con).items():
        if volume and key[4:6] != f"{int(volume):02d}":
            continue
        block = [f"=== {key}", textwrap.fill("TEXT: " + " ".join(text.split()), 110, break_long_words=False)]
        for n, r in enumerate(old.get(key, []), 1):
            known = names.get(r["place_id"], "not identified")
            block.append(f"LISTED {n}: {r['as_printed']} [{r['role']}] = {known}")
        todo.append((key, "\n".join(block) + "\n\n"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "old.json").write_text(json.dumps(old, ensure_ascii=False), encoding="utf-8")
    batches = [[]]
    for item in todo:
        if batches[-1] and sum(len(i[1]) for i in batches[-1]) + len(item[1]) > BATCH:
            batches.append([])
        batches[-1].append(item)
    for number, batch in enumerate(batches, 1):
        parts = [[]]
        for item in batch:
            if parts[-1] and sum(len(i[1]) for i in parts[-1]) + len(item[1]) > PART:
                parts.append([])
            parts[-1].append(item)
        letters = "abcdefghijklmnop"[:len(parts)]
        for letter, part in zip(letters, parts):
            (folder / f"text_{number:02d}{letter}.txt").write_text("".join(i[1] for i in part), encoding="utf-8")
        print(f"batch {number:02d}: {len(batch)} charters, parts {letters}")
    print(f"{len(todo)} charters")


def fold(name):
    name = re.sub(r"\(.*?\)", "", name or "")
    name = unicodedata.normalize("NFKD", name.lower().replace("đ", "d"))
    return " ".join("".join(c for c in name if c.isalnum() or c == " ").split())


def collect(folder):
    con = database()
    body = {k: " ".join(v.split()) for k, v in texts(con).items()}
    known = {}
    for pid, name, name_hr in con.execute("SELECT place_id, name, name_hr FROM place"):
        for n in (name, name_hr):
            known.setdefault(fold(n), set()).add(pid)
    old = json.loads((folder / "old.json").read_text(encoding="utf-8"))
    asked = [line[4:] for p in sorted(folder.glob("text_*.txt"))
             for line in p.read_text(encoding="utf-8").splitlines() if line.startswith("=== ")]
    read = {}
    for path in sorted(folder.glob("out_*.json")):
        read.update(json.loads(path.read_text(encoding="utf-8")))
    missing = [k for k in asked if k not in read]
    count, bad, dropped, unplaced = Counter(), [], [], []
    done = {}
    for key in asked:
        if key in missing:
            continue
        before = old.get(key, [])
        used, seen, rows = set(), set(), []
        for m in read[key].get("places", []):
            quote, role = " ".join(m.get("q", "").split()), ROLES.get(m.get("r"))
            if not quote or not role or quote not in body[key]:
                bad.append((key, quote))
                continue
            n = m.get("old")
            prior = before[n - 1] if isinstance(n, int) and 0 < n <= len(before) else None
            if prior:
                used.add(n)
            place, certainty, note = "", "unreviewed" if m.get("s") else "doubtful", m.get("note", "")
            if prior and prior["place_id"]:
                place, certainty, note = prior["place_id"], prior["certainty"], prior["note"] or note
                count["carried over"] += 1
            else:
                wanted = fold(m.get("m", ""))
                match = known.get(fold(ALIASES.get(wanted, wanted)), set())
                if m.get("m") and len(match) == 1:
                    place = next(iter(match))
                    count["linked by name"] += 1
                elif m.get("m"):
                    unplaced.append((key, quote, m["m"], certainty))
            if (place or quote, role) in seen:
                continue
            seen.add((place or quote, role))
            rows.append(dict(zip(COLUMNS, (key, quote, role, place, certainty, note, "text"))))
        wrong = {int(n): why for n, why in read[key].get("wrong", {}).items()}
        for n, r in enumerate(before, 1):
            if n in used:
                continue
            if n in wrong:
                dropped.append((key, r["as_printed"], wrong[n]))
            elif not (r["place_id"] and any(x["place_id"] == r["place_id"] for x in rows)):
                rows.append({c: r.get(c, "") for c in COLUMNS})
                count["kept from the editor's summary"] += 1
        done[key] = rows
    for key, rows in old.items():
        done.setdefault(key, [{c: r.get(c, "") for c in COLUMNS} for r in rows])
    with OUT.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, COLUMNS)
        out.writeheader()
        for key in sorted(done):
            out.writerows(done[key])
    (folder / "report.json").write_text(json.dumps(
        {"bad_quotes": bad, "dropped": dropped, "not_in_gazetteer": unplaced}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    total = [r for rows in done.values() for r in rows]
    print(f"asked {len(asked)}, not read {len(missing)}: {missing}")
    print(f"rows {len(total)}, with a place {sum(bool(r['place_id']) for r in total)}; {dict(count)}")
    print(f"quotations not in the text (left out) {len(bad)}; listed names judged wrong {len(dropped)}; "
          f"modern name not in the database {len(unplaced)}; see {folder / 'report.json'}")


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("prepare", "collect"):
        sys.exit(__doc__)
    folder = Path(sys.argv[2])
    if sys.argv[1] == "prepare":
        prepare(folder, sys.argv[4] if len(sys.argv) > 4 else None)
    else:
        collect(folder)


if __name__ == "__main__":
    main()
