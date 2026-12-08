"""Summaries written from the charter texts (instructions for the writers: docs/summaries.md).

    python pipeline/summaries.py prepare DIR   batches of charters that have no current summary
    python pipeline/summaries.py collect DIR   puts the writers' files into data/manual/summaries_volNN.csv

DIR is a temporary folder outside the repository. A summary is "current" while the charter's text is the
one it was written from. Charters taken from a newer edition are left out: their rows are made by hand
from that edition's own summary.
"""
import csv
import hashlib
import json
import sqlite3
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUAL = ROOT / "data" / "manual"
COLUMNS = ["document_id", "summary_en", "summary_hr", "doubt_en", "doubt_hr", "source", "text_sha"]
BATCH, PART = 240_000, 48_000          # characters of input for one writer, and for one reading


def sha(text):
    return hashlib.sha1(" ".join(text.split()).encode("utf-8")).hexdigest()[:12]


def database():
    return sqlite3.connect(f"file:{(ROOT / 'db' / 'codex.sqlite').as_posix()}?mode=ro", uri=True)


def rows():
    found = {}
    for path in sorted(MANUAL.glob("summaries_vol*.csv")):
        with path.open(encoding="utf-8", newline="") as f:
            found.update({r["document_id"]: r for r in csv.DictReader(f)})
    return found


def texts(con):
    return dict(con.execute("""SELECT d.document_id, COALESCE(t.body, '') FROM document d
        LEFT JOIN text t ON t.document_id = d.document_id AND t.kind = 'original' ORDER BY 1"""))


def wrap(label, value):
    return textwrap.fill(f"{label}: {' '.join((value or '').split())}", 110, break_long_words=False)


def prepare(folder):
    con = database()
    have = rows()
    newer = {r[0] for r in con.execute("SELECT document_id FROM edition_text")}
    with (MANUAL / "non_latin.csv").open(encoding="utf-8", newline="") as f:
        script = {r["id"]: r["note"] for r in csv.DictReader(f)}
    todo = []
    for key, text in texts(con).items():
        if key in newer or (key in have and have[key]["text_sha"] == sha(text)):
            continue
        note, foot, date_line = con.execute(
            "SELECT source_note, footnotes, date_text FROM document WHERE document_id=?", (key,)).fetchone()
        regest = con.execute("SELECT body FROM text WHERE document_id=? AND kind='regest_hr'", (key,)).fetchone()
        block = [f"=== {key}", wrap("SOURCE NOTE", note)]
        if foot:
            block.append(wrap("EDITOR'S FOOTNOTES", foot))
        if key in script:
            block.append(f"WARNING: {script[key]}")
        block.append(wrap("TEXT", text))
        editor = "\n".join([f"=== {key}", wrap("DATE LINE", date_line), wrap("EDITOR'S SUMMARY", (regest or [''])[0])])
        todo.append((key, "\n".join(block) + "\n\n", editor + "\n\n"))
    folder.mkdir(parents=True, exist_ok=True)
    batches, size = [[]], 0
    for item in todo:
        if batches[-1] and size + len(item[1]) > BATCH:
            batches.append([])
            size = 0
        batches[-1].append(item)
        size += len(item[1])
    for number, batch in enumerate(batches, 1):
        if not batch:
            continue
        parts, size = [[]], 0
        for item in batch:
            if parts[-1] and size + len(item[1]) > PART:
                parts.append([])
                size = 0
            parts[-1].append(item)
            size += len(item[1])
        for letter, part in zip("abcdefghijklmnop", parts):
            name = f"{number:02d}{letter}"
            (folder / f"text_{name}.txt").write_text("".join(i[1] for i in part), encoding="utf-8")
            (folder / f"editor_{name}.txt").write_text("".join(i[2] for i in part), encoding="utf-8")
        print(f"batch {number:02d}: {len(batch)} charters, parts {''.join('abcdefghijklmnop'[:len(parts)])}")
    print(f"{len(todo)} charters to summarise")


def collect(folder):
    con = database()
    text = texts(con)
    english, croatian = {}, {}
    for pattern, store in (("en_*.json", english), ("hr_*.json", croatian)):
        for path in sorted(folder.glob(pattern)):
            store.update(json.loads(path.read_text(encoding="utf-8")))
    wanted = {p.read_text(encoding="utf-8") for p in folder.glob("text_*.txt")}
    asked = [line[4:] for block in wanted for line in block.splitlines() if line.startswith("=== ")]
    missing = sorted(k for k in asked if not croatian.get(k, {}).get("hr") or not
                     (croatian.get(k, {}).get("en") or english.get(k, {}).get("en")))
    have = rows()
    for key in asked:
        if key in missing:
            continue
        second = croatian[key]
        have[key] = {
            "document_id": key, "summary_en": (second.get("en") or english[key]["en"]).strip(),
            "summary_hr": second["hr"].strip(), "doubt_en": (second.get("doubt_en") or "").strip(),
            "doubt_hr": (second.get("doubt_hr") or "").strip(), "source": "charter", "text_sha": sha(text[key]),
        }
    for volume in sorted({k[4:6] for k in have}):
        with (MANUAL / f"summaries_vol{volume}.csv").open("w", encoding="utf-8", newline="") as f:
            out = csv.DictWriter(f, COLUMNS)
            out.writeheader()
            out.writerows(have[k] for k in sorted(have) if k[4:6] == volume)
    print(f"asked {len(asked)}, stored {len(asked) - len(missing)}, missing {missing}")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("prepare", "collect"):
        sys.exit(__doc__)
    {"prepare": prepare, "collect": collect}[sys.argv[1]](Path(sys.argv[2]))


if __name__ == "__main__":
    main()
