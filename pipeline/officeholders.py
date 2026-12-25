"""Charters that name office-holders covered by the Subsidia series (which book: skill volume-dates).

    python -I pipeline/officeholders.py --volume 8 9 10 [--office esztergom]     list them, with the words of the text

It only finds the passages; the names and dates are compared with the book by reading. Offices are found by
the Latin title standing near the name of the church, so an unusual wording can be missed.
"""
import argparse
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = r"(?:pr[ae]+posit|lector|cantor|custo[sd]|archidiacon|canonic|decan)\w*"
# office: (book of the series, years it covers, pattern of the church)
CHURCHES = {
    "esztergom": (9, 1100, 1543, r"Strigoni\w*"),
    "nitra": (10, 1111, 1526, r"Nitri\w*"),
    "kalocsa": (11, 1200, 1529, r"(?:Coloc|Colocz|Bachi|Bachy|Tit[uv]?l)\w*"),
    "bratislava": (12, 1204, 1462, r"(?:Poson|Pozon|Posson)\w*"),
    "vac": (16, 1200, 1543, r"(?:Vaci|Waci|Vachi|Wachi)\w*"),
    "provosts": (4, 1387, 1437, r"(?:Zagrab|Chasm|Pos+eg|Quinque|Bo[sz]n|Alben|Budens|Agrien|Waradien|Varadien)\w*"),
}


def passages(text, office):
    church = CHURCHES[office][3]
    title = r"pr[ae]+posit\w*" if office == "provosts" else TITLE
    pattern = rf"\b{title}(?:\W+\w+){{0,3}}?\W+{church}|\b{church}(?:\W+\w+){{0,2}}?\W+{title}"
    return [text[max(0, m.start() - 70):m.end() + 40] for m in re.finditer(pattern, text)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--volume", type=int, nargs="+", required=True)
    parser.add_argument("--office", choices=[*CHURCHES, "palatine"])
    args = parser.parse_args()
    con = sqlite3.connect(f"file:{(ROOT / 'db' / 'codex.sqlite').as_posix()}?mode=ro", uri=True)
    offices = [args.office] if args.office else [*CHURCHES, "palatine"]
    rows = [(d, y, " ".join(b.split())) for d, y, b in con.execute(
        "SELECT d.document_id, d.year, t.body FROM document d JOIN text t ON t.document_id = d.document_id "
        "WHERE t.kind = 'original' ORDER BY d.document_id") if int(d[4:6]) in args.volume]
    for office in offices:
        book, first, last = CHURCHES[office][:3] if office in CHURCHES else (5, 1000, 1342)
        found = []
        for document, year, text in rows:
            if year and not first <= year <= last:
                continue
            hits = (passages(text, office) if office in CHURCHES else
                    [text[max(0, m.start() - 60):m.end() + 60] for m in re.finditer(r"\b(?:vice)?palatin\w*", text)])
            if hits:
                found.append((document, year, hits))
        print(f"== {office} (book {book}, {first}–{last}): {len(found)} charters")
        for document, year, hits in found:
            print(f"{document[4:]} {year} | " + " // ".join(hits[:3]))


if __name__ == "__main__":
    main()
