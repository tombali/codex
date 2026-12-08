"""Accuracy sample: random charters, one row for each thing the site claims about them.

A person fills in `verdict` (right / wrong / unsure) and, where wrong, `correction`.

    python pipeline/sample.py            write data/review/sample_01.csv
    python pipeline/sample.py --score    error rates from the verdicts filled in
    python pipeline/sample.py --ids      the charters in the sample

A file with verdicts in it is never overwritten.
"""
import csv
import random
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "review" / "sample_01.csv"
SIZE, SEED = 50, 1301
SITE = "http://127.0.0.1:8765/charter.html?lang=hr&id="
COLUMNS = ["charter", "link", "field", "our_value", "compare_with", "verdict", "correction"]
VERDICTS = {"right": "right", "r": "right", "točno": "right", "t": "right",
            "wrong": "wrong", "w": "wrong", "krivo": "wrong", "k": "wrong",
            "unsure": "unsure", "u": "unsure", "?": "unsure", "nesigurno": "unsure", "n": "unsure"}


def ids(con):
    every = [r[0] for r in con.execute("SELECT document_id FROM document ORDER BY document_id")]
    return sorted(random.Random(SEED).sample(every, SIZE))


def label(document_id):
    volume, number = document_id.split("-")[1:]
    return f"{ {'08': 'VIII', '09': 'IX'}.get(volume, volume)}/{int(number)}"


def claims(con, key):
    """(field, our value, what to compare it with)"""
    doc = con.execute("SELECT * FROM document WHERE document_id=?", (key,)).fetchone()
    texts = dict(con.execute("SELECT kind, body FROM text WHERE document_id=?", (key,)))
    classes = {}
    for kind, value in con.execute("SELECT kind, value FROM classification WHERE document_id=?", (key,)):
        classes[kind] = value
    place = con.execute("SELECT name FROM place WHERE place_id=?", (doc["issue_place_id"],)).fetchone()
    date = "-".join(f"{v:02d}" for v in (doc["year"], doc["month"], doc["day"]) if v) or "none"
    yield "date", date, f"date line: {doc['date_text']}; the dating clause in the text"
    yield "place of writing", place[0] if place else "not mapped", f"printed: {doc['issue_place_printed'] or '-'}"
    yield "issuer", classes.get("issuer"), "the opening of the text"
    yield "action", classes.get("action"), "the text"
    yield "form", classes.get("form"), "new act, confirmation or transcript"
    yield "text rests on", classes.get("tradition"), f"source note: {doc['source_note']}"
    yield "archive", classes.get("archive"), "source note"
    if texts.get("summary_en"):
        yield "English summary", texts["summary_en"], "the Latin text"
    for row in con.execute("""SELECT m.as_printed, m.role, p.name, m.certainty FROM place_mention m
            LEFT JOIN place p USING (place_id) WHERE m.document_id=?""", (key,)):
        doubt = " (marked doubtful)" if row["certainty"] == "doubtful" else ""
        yield "place named", f"{row['as_printed']} = {row['name'] or 'not identified'}{doubt}", row["role"]
    for row in con.execute("SELECT kind, object, amount, unit, quote FROM price WHERE document_id=?", (key,)):
        yield "price", f"{row['kind']}, {row['object']}: {row['amount']:g} {row['unit']}", row["quote"]
    for row in con.execute("SELECT kind, target_id, cited, by_en FROM charter_link WHERE document_id=?", (key,)):
        target = label(row["target_id"]) if row["target_id"] else f"{row['by_en'] or ''} {row['cited'] or ''}"
        yield "link", f"{row['kind']}: {target.strip()}", "the text"


def write(con):
    if OUT.exists() and any(r["verdict"].strip() for r in read()):
        sys.exit(f"{OUT} already has verdicts: not overwritten")
    rows = [[label(key), SITE + key, field, value, compare, "", ""]
            for key in ids(con) for field, value, compare in claims(con, key)]
    # semicolons and a byte-order mark: Excel with Croatian settings opens it as a table
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        out = csv.writer(f, delimiter=";")
        out.writerow(COLUMNS)
        out.writerows([[" ".join(str(cell).split()) for cell in row] for row in rows])
    print(f"{OUT.relative_to(ROOT)}: {SIZE} charters, {len(rows)} claims")


def read():
    raw = OUT.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:          # Excel's plain "CSV" saves in the Windows code page
        text = raw.decode("cp1250")
    return list(csv.DictReader(text.splitlines(), delimiter=";"))


def score():
    tally = {}
    for row in read():
        given = row["verdict"].strip().lower()
        verdict = VERDICTS.get(given, "not understood" if given else "not checked")
        entry = tally.setdefault(row["field"], {})
        entry[verdict] = entry.get(verdict, 0) + 1
    print(f"{'field':18}{'right':>7}{'wrong':>7}{'unsure':>8}{'unchecked':>11}   wrong of those judged")
    for field, e in tally.items():
        judged = e.get("right", 0) + e.get("wrong", 0)
        rate = f"{e.get('wrong', 0) / judged:.0%} ({e.get('wrong', 0)}/{judged})" if judged else "-"
        print(f"{field:18}{e.get('right', 0):7}{e.get('wrong', 0):7}{e.get('unsure', 0):8}"
              f"{e.get('not checked', 0):11}   {rate}")
        if e.get("not understood"):
            print(f"  {e['not understood']} verdicts not understood: use right, wrong or unsure")


def main():
    if "--score" in sys.argv:
        return score()
    con = sqlite3.connect(ROOT / "db" / "codex.sqlite")
    con.row_factory = sqlite3.Row
    if "--ids" in sys.argv:
        print(" ".join(ids(con)))
    else:
        write(con)


if __name__ == "__main__":
    main()
