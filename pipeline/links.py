"""Candidates for data/manual/charter_links.csv: dates that a volume's charters cite, matched to charters in the database.

    python pipeline/links.py suggest --volume 13 [--all]

Reads each charter's Croatian summary, source note and footnotes (the edition's apparatus: »prijepis kaptola zagrebačkog
od g. 1363. 14. augusta«, »(Slijedi listina kralja Ljudevita od 21. decembra 1360.)«, »potvrđuje povelju … od 6. juna
1328.«) and lists every full date with the charters stored under it (any volume, with the edition's date line too).
Without --all, charters that already have a link row are left out. Read each case before writing a row: a date may
be the copy's own, a court term or a quoted act outside the books (then the row has `cited` and no target).
"""
import argparse
import csv
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONTH = {"januar": 1, "siječ": 1, "februar": 2, "veljač": 2, "mart": 3, "ožuj": 3, "april": 4, "trav": 4, "maj": 5,
         "svib": 5, "jun": 6, "lip": 6, "jul": 7, "srp": 7, "august": 8, "kolov": 8, "septemb": 9, "ruj": 9,
         "oktob": 10, "listop": 10, "novemb": 11, "studen": 11, "decemb": 12, "prosin": 12}
MONTH_RX = "|".join(sorted(MONTH, key=len, reverse=True))
# »21. decembra 1360«, »g. 1363. 14. augusta«, »1360. 21. decembra«
DMY = re.compile(rf"\b(\d{{1,2}})\. ?({MONTH_RX})\w*\.?,? (?:g\. )?(1[23]\d\d)")
YDM = re.compile(rf"\b(1[23]\d\d)\.?,? (\d{{1,2}})\. ?({MONTH_RX})\w*")


def dates(text):
    for m in DMY.finditer(text):
        yield (int(m.group(3)), MONTH[m.group(2)], int(m.group(1))), m.start()
    for m in YDM.finditer(text):
        yield (int(m.group(1)), MONTH[m.group(3)], int(m.group(2))), m.start()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["suggest"])
    ap.add_argument("--volume", type=int, required=True)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    con = sqlite3.connect(f"file:{(ROOT / 'db' / 'codex.sqlite').as_posix()}?mode=ro", uri=True)
    linked = {r["document_id"] for r in csv.DictReader(open(ROOT / "data/manual/charter_links.csv", encoding="utf-8"))}
    by_date = {}
    for key, y, m, d, line in con.execute("SELECT document_id, year, month, day, date_text FROM document"):
        by_date.setdefault((y, m, d), []).append(f"{key} [{line}]")
    prefix = f"cdc-{args.volume:02d}-"
    rows = con.execute("""SELECT d.document_id, d.year, d.month, d.day, d.source_note, d.footnotes, t.body FROM document d
        LEFT JOIN text t ON t.document_id = d.document_id AND t.kind = 'regest_hr'
        WHERE d.document_id LIKE ? ORDER BY 1""", (prefix + "%",))
    shown = 0
    for key, y, m, d, note, foot, regest in rows:
        if key in linked and not args.all:
            continue
        lines = []
        for field, text in (("summary", regest), ("source", note), ("footnote", foot)):
            text = " ".join((text or "").split())
            for when, at in dates(text):
                if when == (y, m, d):
                    continue
                hits = [h for h in by_date.get(when, []) if not h.startswith(key)]
                context = text[max(0, at - 70):at + 30]
                lines.append(f"   {field}: {when[0]}-{when[1]:02d}-{when[2]:02d}  …{context}…\n"
                             f"      -> {'; '.join(hits) if hits else 'not in the database'}")
        if lines:
            shown += 1
            print(f"== {key} ({y}-{m}-{d})")
            print("\n".join(dict.fromkeys(lines)))
    print(f"{shown} charters with cited dates")


if __name__ == "__main__":
    main()
