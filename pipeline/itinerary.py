"""Where the king or queen of Hungary was, 1382-1438 (Engel - C. Tóth 2005, a local PDF).

    python -I pipeline/itinerary.py at 1394-03-27 [--days 20]     stays around a date
    python -I pipeline/itinerary.py check --volume 17             royal charters beside the stays of those days

Read from the text layer of sources/secondary/itineraria/engel_toth2005.pdf (its OCR has slips: »Szene« is Szenc).
Queen Elizabeth the elder and Barbara are included. [Brackets] are the authors' additions. Always read the footnote
on the printed page before changing a date: the authors correct some charters there. Cite as `engeltoth2005`.
"""
import argparse
import datetime
import re
import sqlite3
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "sources" / "secondary" / "itineraria" / "engel_toth2005.pdf"
MONTHS = ("jan", "febr", "márc", "ápr", "máj", "jún", "júl", "aug", "szept", "okt", "nov", "dec")
MONTH = "|".join(MONTHS)
DAY = r"(\d{1,2}|[lI])"
ROW = re.compile(rf"^\[?-?({MONTH})\. ?{DAY}[.,]*(?: ?[-–—]+ ?(?:({MONTH})\. ?)?(?:{DAY}[.,]*)?)?\]? *(.*)$")


def number(text):
    return 1 if text in ("l", "I") else int(text)


def day(year, month, number_):
    try:
        return datetime.date(year, MONTHS.index(month) + 1, number_)
    except ValueError:
        return None


def stays():
    """(who, first day, last day, place, PDF page) in the order of the book."""
    who = year = previous = None
    for page_no, page in enumerate(pymupdf.open(PDF), 1):
        rows = {}
        for x, _, _, bottom, word, *_ in page.get_text("words"):
            line = next((y for y in rows if abs(y - bottom) < 5), bottom)
            rows.setdefault(line, []).append((x, word))
        lines = [" ".join(w for _, w in sorted(rows[y])) for y in sorted(rows)]
        for line in lines:
            if re.search(r"(?:mutató|Verzeichnis)", line):
                who = None                              # the indexes of persons after each part
            title = re.match(r"(MÁRIA|ZSIGMOND|ERZSÉBET|BORBÁLA) KIRÁLY\w* ITINER", line)
            if title:
                who, year, previous = title.group(1).capitalize(), None, None
            elif re.search(r"KÖNIGIN ELISABETH", line):     # her Hungarian title is lost in the text layer
                who, year, previous = "Erzsébet", None, None
            if not who:
                continue
            if re.fullmatch(r"\[?1[34]\d\d\.?\]?", line.strip()):
                year, previous = int(re.search(r"\d{4}", line).group()), None
                continue
            found = ROW.match(line.replace("—", "-"))
            if not (found and year):
                continue
            month, first, month2, last, place = found.groups()
            start = day(year, month, number(first))
            # some year headings (1393) are missing in the text layer: the months start again
            if start and previous and (previous - start).days > 60:
                year += 1
                start = day(year, month, number(first))
            previous = start or previous
            end = day(year, month2 or month, number(last)) if last else start
            place = re.sub(r"(?<=[^\d ])[\d £?*]+$|\s\d+$", "", place).strip(" ]")
            if start and end and re.match(r"\[?[A-ZÁÉÍÓÖŐÚÜŰa]", place) and "(" not in place:
                yield who, start, max(start, end), place, page_no


def near(all_stays, date, days):
    gap = datetime.timedelta(days)
    return [s for s in all_stays if s[1] - gap <= date <= s[2] + gap]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("at", "check"))
    p.add_argument("date", nargs="?")
    p.add_argument("--days", type=int, default=15)
    p.add_argument("--volume", type=int)
    a = p.parse_args()
    known = list(stays())
    if a.command == "at":
        for who, start, end, place, page in near(known, datetime.date.fromisoformat(a.date), a.days):
            print(f"{who:9} {start} – {end}  {place}  (PDF p. {page})")
        return
    con = sqlite3.connect(ROOT / "db" / "codex.sqlite")
    rows = con.execute(
        """SELECT d.document_id, year, month, day, coalesce(p.name, d.issue_place_printed, '-') FROM document d
           JOIN classification c ON c.document_id = d.document_id AND c.kind = 'issuer' AND c.value = 'King or queen'
           LEFT JOIN place p ON p.place_id = d.issue_place_id
           WHERE d.document_id LIKE ? AND year BETWEEN 1382 AND 1438 AND month AND day ORDER BY 1""",
        (f"cdc-{a.volume:02d}-%",)).fetchall()
    for key, y, m, d, place in rows:
        date = datetime.date(y, m, d)
        here = [f"{s[0]}: {s[3]}" for s in near(known, date, 0)]
        around = [f"{s[0]} {s[1]:%d.%m}–{s[2]:%d.%m} {s[3]}" for s in near(known, date, 7)] if not here else []
        print(f"{key} {date} {place} | {'; '.join(here) or 'not that day; near: ' + '; '.join(around)}")
    print(f"{len(rows)} royal charters dated to the day; the comparison is by eye (names are Hungarian)")


if __name__ == "__main__":
    main()
