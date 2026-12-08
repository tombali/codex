"""Look into the built database without writing a query each time.

    python pipeline/show.py 08-301 [09-5 ...] [--text] [--chars 600]   one or more charters
    python pipeline/show.py --find REGEX [--in original|regest_hr|summary_en|source_note|footnotes]
                            [--volume 8] [--limit 40]                  search, with context
    python pipeline/show.py --sheet [--volume 8] [--from 1 --to 100]   one line a charter, for review
    python pipeline/show.py --sql "SELECT ..."                         anything else (read only)
"""
import argparse
import re
import sqlite3
import sys
from pathlib import Path

from manual import charter_id

ROOT = Path(__file__).resolve().parent.parent
TEXTS = ("original", "regest_hr", "summary_en", "summary_hr")


def database():
    return sqlite3.connect(f"file:{(ROOT / 'db' / 'codex.sqlite').as_posix()}?mode=ro", uri=True)


def one(con, key, full, chars):
    row = con.execute("""SELECT document_id, year, month, day, date_text, issue_place_printed, issue_place_id,
        source_note, footnotes, pdf_page FROM document WHERE document_id=?""", (key,)).fetchone()
    if not row:
        print(key, "not found")
        return
    classes = dict(con.execute("SELECT kind, value FROM classification WHERE document_id=?", (key,)))
    print(f"== {key}  {row[1]}-{row[2]}-{row[3]}  [{row[4]}]  place {row[5]} {row[6] or ''}  pdf p. {row[9]}")
    print("   " + " | ".join(f"{k}: {v}" for k, v in classes.items()))
    for kind, body in con.execute("SELECT kind, body FROM text WHERE document_id=?", (key,)):
        if kind in ("summary_en", "regest_hr") or full and kind in TEXTS:
            print(f"   {kind}: {body}")
        elif kind == "original":
            body = " ".join(body.split())
            cut = body if len(body) <= chars else f"{body[:chars * 2 // 3]} […] {body[-chars // 3:]}"
            print(f"   latin: {cut}")
    named = con.execute("""SELECT m.as_printed, m.role, p.name, m.certainty FROM place_mention m
        LEFT JOIN place p USING (place_id) WHERE document_id=?""", (key,)).fetchall()
    if named:
        print("   places: " + "; ".join(
            f"{q} [{role[0]}] = {name or '?'}{' (doubtful)' if sure == 'doubtful' else ''}"
            for q, role, name, sure in named))
    if full:
        print(f"   source note: {row[7]}\n   footnotes: {row[8]}")


def search(con, pattern, field, volume, limit):
    if field in TEXTS:
        rows = con.execute("SELECT document_id, body FROM text WHERE kind=? ORDER BY 1", (field,))
    else:
        rows = con.execute(f"SELECT document_id, {field} FROM document ORDER BY 1")
    rx, found, charters = re.compile(pattern), 0, set()
    for key, body in rows:
        if volume and int(key[4:6]) != volume:
            continue
        body = " ".join((body or "").split())
        for m in rx.finditer(body):
            found += 1
            charters.add(key)
            if found <= limit:
                print(f"{key[4:]}  …{body[max(0, m.start() - 60):m.end() + 60]}…")
    print(f"{found} matches in {len(charters)} charters" + (f" (first {limit} shown)" if found > limit else ""))


def sheet(con, volume, first, last):
    rows = con.execute("""SELECT d.document_id,
        (SELECT value FROM classification c WHERE c.document_id=d.document_id AND kind='issuer'),
        (SELECT value FROM classification c WHERE c.document_id=d.document_id AND kind='action'),
        (SELECT body FROM text t WHERE t.document_id=d.document_id AND kind='original'),
        (SELECT body FROM text t WHERE t.document_id=d.document_id AND kind='summary_en')
        FROM document d WHERE d.number BETWEEN ? AND ? ORDER BY 1""", (first, last))
    for key, issuer, action, latin, summary in rows:
        if not volume or int(key[4:6]) == volume:
            print(f"{key[4:]} {issuer} / {action} | {' '.join((latin or '').split())[:50]} | {(summary or '')[:220]}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ids", nargs="*")
    p.add_argument("--text", action="store_true")
    p.add_argument("--chars", type=int, default=600)
    p.add_argument("--find")
    p.add_argument("--in", dest="field", default="original", choices=(*TEXTS, "source_note", "footnotes", "date_text"))
    p.add_argument("--volume", type=int)
    p.add_argument("--limit", type=int, default=40)
    p.add_argument("--sheet", action="store_true")
    p.add_argument("--from", dest="first", type=int, default=1)
    p.add_argument("--to", dest="last", type=int, default=9999)
    p.add_argument("--sql")
    a = p.parse_args()
    con = database()
    if a.sql:
        rows = con.execute(a.sql).fetchmany(a.limit + 1)
        for r in rows[:a.limit]:
            print(" | ".join(str(v) for v in r))
        print(f"{min(len(rows), a.limit)} rows" + (" (more)" if len(rows) > a.limit else ""))
    elif a.find:
        search(con, a.find, a.field, a.volume, a.limit)
    elif a.sheet:
        sheet(con, a.volume, a.first, a.last)
    elif a.ids:
        for key in a.ids:
            one(con, charter_id(key), a.text, a.chars)
    else:
        p.print_help()


if __name__ == "__main__":
    main()
