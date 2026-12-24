"""Which charters of a CDC volume a local PDF cites, and which of them are already cited from it.

    python -I pipeline/cites.py --volume 10 --in begonja_thesis [--key begonja2017] [--context 160]
    python -I pipeline/cites.py --volume 8 9 10 --cited      (every cited work with a local PDF: new references only)

Finds references such as »CD 10, dok. 115«, »CD vol. 10, no. 14, 16«, »CD X, doc. 9, pp. 10-11«,
»CD 10, str. 376, isp. 281«, »Codex diplomaticus, 11/1913: 46, No. 34«, »Smičiklas 1913, 129, br. 95«
(the volume's year for its number), »CDS XIII. nr. 54« and »DZ XI, 352«, »Ibid., no. 169« (after a reference to the same volume) and bare numbers
(»CD, X, 55«, »CD X. 235«). Authors use a bare number for a page (Radovan, Kampuš) or for the charter number
(Halász's appendix), so both readings are listed unless --bare page|number says which this work uses. When a reference gives both
a page and a number that disagree, both charters are listed and the line says so (an author's slip, or a
number from another volume). The PDF text comes from pdfgrep's cache (OCR for pages without a usable text layer):
read each passage before citing it, and check OCR'd numbers on the page image.
--key marks the charters that already have a charter_literature row for that work.
"""
import argparse
import bisect
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # run with -I: only pipeline/ is added, not the cwd
from pdfgrep import SOURCES, pages  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11,
         "XII": 12, "XIII": 13, "XIV": 14, "XV": 15, "XVI": 16, "XVII": 17, "XVIII": 18}
PREFIX = r"(?:\bCDCDS|\bCDS|\bDZ|\bS?CDC?r?|\bCod\.(?:\s*dipl\.)?|\bCodex\s+diplomaticus(?:\s+regni[^,;]{0,70})?|\bSmičiklas|\bSm\.)"
VOL = r"(?:vol[.,]\s*|sv\.\s*|knj\.\s*|tom\.\s*)?(\d{1,2}|[IVX]{1,6})\b(?:\s*/\s*\d{4}\b)?"   # »11/1913«
MARK = r"(?:dok|doc|no|nr|br|isp|n)[.,]?\s*(\d{1,3})(?!\d)"   # »no, 383«: an OCR comma
PAGE = r"(?:str|pp?|s)\.?\s*(\d{1,3})(?:\s*[-–—]\s*\d+)?"
RANGE = r"(?:\s*[-–—]\s*\d+)?"
# groups: 1 volume, 2 parenthesis (edition details), 3 page before a number, 4 number, 5 »str./p.« before a bare
# number, 6 the bare number (a page, or a number: authors differ, so both are listed unless --bare says which)
REF = re.compile(PREFIX + r"\s*,?\s*" + VOL + r"(?:\s*:\s*\d{4}\s*[-–]\s*\d{4})?\s*(\([^)]{0,140}\))?\s*[,.:]?\s*"
                 r"(?:(?:(?:str|pp?|s)\.?\s*)?(\d{1,3})" + RANGE + r"\s*,\s*(?=" + MARK.replace("(\\d", "(?:\\d") + r"))?"   # a page, with or without »str.«, before »nr. 3«
                 r"(?:" + MARK + r"|((?:str|pp?|s)\.?\s*)?(\d{1,3})(?!\d)" + RANGE + r"(?![\d.]*\s*(?:godin|g\.)))", re.I)
PAGE_MORE = re.compile(r"\s*(?:,|\bi\b|\band\b)\s*((?:str|pp?|s)\.?\s*)?(\d{1,3})(?!\d)(\s*[-–—]\s*\d+)?"   # »str. 21, str. 23«
                       r"(?!\s*\.\s*\d{1,2}\s*\.\s*\d{3,4})(?![\d.]*\s*(?:godin|g\.))(?!\s*\.\s*[IVX]+\.)(?=\s*[,;)\].]|\s+(?:i|and|et)\b|\s*$)", re.I)
BARE_MORE = re.compile(r"\s*(?:,|\bi\b|\band\b|\bet\b)\s*(\d{1,3})(?:\s*[-–—]\s*(\d{1,3}))?(?!\s*\.\s*\d{1,2}\s*\.\s*\d{3,4})(?![\d.]*\s*(?:godin|g\.))(?!\s*\.\s*[IVX]+\.)(?=\s*[,;)\].]|\s+(?:i|and|et)\b|\s*$)", re.I)
# both: a list item may not be a year (»1333. godine«) or the start of a date (»6. 6. 1333«)
NUMBER_RANGE = re.compile(r"\s*[-–—]\s*(\d{1,3})(?!\d)")
TAIL = re.compile(r"(?:\s*,\s*" + PAGE + r")?(?:\s*\([^)]{0,30}\))?", re.I)
IBID = re.compile(r"\b(?:ibid|isto|ibidem)\.?,?\s*(?:vol[.,]\s*(\d{1,2})\s*,\s*)?" + MARK, re.I)   # »ibid. vol. 8, no. 467«
IBID_PAGE = re.compile(r"\s*,\s*(?:str|pp?|s)\.?\s*(\d{1,3})(?!\d)", re.I)   # »Isto, dok. 396, str. 264«
MORE = re.compile(r"\s*[;,]\s*(?:(?:ibid|isto)\.?,?\s*)?(?:" + PAGE + r"\s*,\s*)?" + MARK + r"(?:\s*,\s*" + PAGE + r")?", re.I)


# author-date citations (»Smičiklas 1913, 129, br. 95«): the year of a CDC volume stands for its number
CDC_YEARS = {"1904": 2, "1905": 3, "1906": 4, "1907": 5, "1908": 6, "1909": 7, "1910": 8, "1911": 9, "1912": 10,
             "1913": 11, "1914": 12}
AUTHOR_DATE = re.compile(r"(\bSmičiklas,?\s*)(19(?:0[4-9]|1[0-4]))(?=\s*,\s*\d)")


def volume_pages(volume):
    """Sorted (printed page, charter number) of a volume."""
    path = ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return sorted((r["printed_page"], r["number"]) for r in rows if r.get("printed_page"))


def on_page(table, page):
    """The last charter that starts on or before that page."""
    i = bisect.bisect_right([p for p, _ in table], page) - 1
    return table[i][1] if i >= 0 else None


def starting_on(table, page):
    """Every charter that starts on that page."""
    return [n for p, n in table if p == page]


def runs_onto(table, page):
    """The charter before the one starting on `page`, if one starts there: its end may be what is cited."""
    i = bisect.bisect_right([p for p, _ in table], page) - 1
    return table[i - 1][1] if i > 0 and table[i][0] == page else None


def spans(table, number, page):
    """Does charter `number` start on or before `page` and run onto it (the next charter starts there or later)?"""
    starts = dict((n, pg) for pg, n in table)
    later = [pg for pg, n in table if n > number]
    return number in starts and starts[number] <= page <= (min(later) if later else page)


def vol_number(token):
    return int(token) if token.isdigit() else ROMAN.get(token.upper())


def bare_page(found, table, page_only, page_word, bare, start):
    """The charters a page reference (or a bare number) may mean: the one starting there, others starting on the same page,
    and the one before, whose end may be meant; a bare number is also read as a charter number unless --bare says otherwise."""
    p = on_page(table, int(page_only))
    if page_word or bare in ("both", "page"):
        if p is not None:
            found.append((p, f"page {page_only}" + ("" if page_word or bare == "page" else f" (or no. {page_only})"), start))
            for q in starting_on(table, int(page_only)):      # several charters may start on the page
                if q != p:
                    found.append((q, f"page {page_only} (no. {q} also starts there)", start))
            if (q := runs_onto(table, int(page_only))) is not None:
                found.append((q, f"page {page_only}, if the end of no. {q} is meant (no. {p} starts there)", start))
    if not page_word and bare in ("both", "number") and (bare == "number" or p != int(page_only)):
        found.append((int(page_only), "no. " + page_only + ("" if bare == "number" else f" (or page {page_only})"), start))


def references(text, volume, table, bare="both"):
    """(charter number, how it was found, offset) for each reference to `volume` in one page's text."""
    found, last, pos = [], None, 0
    text = AUTHOR_DATE.sub(lambda m: m.group(1) + str(CDC_YEARS[m.group(2)]).ljust(4), text)   # same length: offsets hold
    events = sorted([(m.start(), "ref", m) for m in REF.finditer(text)] + [(m.start(), "ibid", m) for m in IBID.finditer(text)],
                    key=lambda e: e[0])
    for start, kind, m in events:
        if start < pos:
            continue
        if kind == "ibid":
            last = int(m.group(1)) if m.group(1) else last
            if last == volume:
                n, how = int(m.group(2)), "ibid"
                if (pg := IBID_PAGE.match(text, m.end())) and not spans(table, n, int(pg.group(1))):
                    how = f"ibid; its page {pg.group(1)} does not fit no. {n}: probably another work"   # »Isto« after a Ljubić reference
                found.append((n, how, start))
            continue
        last = vol_number(m.group(1))
        if last != volume:
            continue
        page_before, number, page_word, page_only = m.group(3), m.group(4), m.group(5), m.group(6)
        if number:
            n = int(number)
            how = "number"
            if page_before:
                p = on_page(table, int(page_before))
                if p is not None and p != n and not spans(table, n, int(page_before)):
                    how = f"number; its page {page_before} is no. {p}"
                    found.append((p, f"page {page_before} (number given: {n})", start))
            found.append((n, how, start))
        elif page_only:
            page_word = page_word or ("range or beyond the last number" if re.match(r"\d+\s*[-–—]\s*\d", text[m.start(6):m.end()])
                                      or int(page_only) > max(n for _, n in table) else None)   # »326–327«, or no such number
            bare_page(found, table, page_only, page_word, bare, start)
        pos = m.end()
        if page_only and not number:                      # »str. 21, str. 23« / »str. 64, 122, 123«: more pages
            while (more_page := PAGE_MORE.match(text, pos)):
                q = more_page.group(2)
                if int(q) <= int(page_only) and not more_page.group(1):
                    break                                 # »str. 280, 12« is not a later page of the list
                word = page_word or more_page.group(1) or ("range or beyond the last number" if more_page.group(3)
                                                           or int(q) > max(n for _, n in table) else None)
                bare_page(found, table, q, word, bare, more_page.start(2))
                page_only, pos = q, more_page.end()
        if number and (rng := NUMBER_RANGE.match(text, pos)):   # »dok. 408–409«
            n, last_n = int(number), int(rng.group(1))
            if n < last_n <= n + 20 and not spans(table, n, last_n):
                found.extend((k, "number (range)", start) for k in range(n + 1, last_n + 1))
                pos = rng.end()
        if number:                                        # »dok. 34, 94, 123–129«: after a number, bare ones are numbers too
            while (bare_more := BARE_MORE.match(text, pos)):
                a, b = int(bare_more.group(1)), int(bare_more.group(2) or bare_more.group(1))
                if spans(table, found[-1][0], a):         # »no. 23, 26«: 26 is the page of no. 23, not a number
                    pos = bare_more.end()
                    break
                if b < a or b - a > 20:
                    break
                found.extend((k, "number (list)", bare_more.start()) for k in range(a, b + 1))
                pos = bare_more.end()
        while True:
            if (tail := TAIL.match(text, pos)):          # », str. 33–34 (1302.)« after a number: skip to the next item
                pos = tail.end()
            if found and (page := BARE_MORE.match(text, pos)) and spans(table, found[-1][0], int(page.group(1))):
                pos = page.end()                          # »no. 384, 466; no. 385«: 466 is the page of no. 384
            if not (more := MORE.match(text, pos)):
                break            # »; str. 553, isp. 388« / », no. 210, 280-1«
            found.append((int(more.group(2)), "number (continued)", more.start()))
            pos = more.end()
    return found


def scan(files, volume, table, bare, context):
    """{charter number: [(pdf, page, OCR'd?, how, passage)]} for references to `volume` in the files."""
    hits = defaultdict(list)
    for pdf in files:
        texts, ocred = pages(pdf)
        for index, text in enumerate(texts):
            for number, how, at in references(text, volume, table, bare):
                hits[number].append((pdf, index + 1, index in ocred, how, text[max(0, at - context):at + 60]))
    return hits


def cited_rows():
    with open(ROOT / "data" / "manual" / "charter_literature.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def report(hits, volume, cited, only_new=False):
    for number in sorted(hits):
        key = f"cdc-{volume:02d}-{number:04d}"
        if only_new and key in cited:
            continue
        first = hits[number][0]
        where = ", ".join(sorted({f"p.{h[1]}{' (OCR)' if h[2] else ''}" for h in hits[number]}, key=lambda s: int(re.sub(r'\D', '', s))))
        print(f"{key}  {'CITED  ' if key in cited else 'new    '}PDF {where}  [{first[3]}]")
        print(f"      … {' '.join(first[4].split())}")


# a key whose PDF is not in the folder of that name (nekic2015/ holds Nekić's article, the key is his thesis)
LOCAL = {"nekic2015": "nekic2015_thesis"}


def local_files(key, pdfs):
    """The PDFs of a work: a folder or file named exactly by its key (a looser match could be another work)."""
    key = LOCAL.get(key, key)
    return [f for f in pdfs if f.parent.name.lower() == key.lower() or f.stem.lower() == key.lower()]


def sweep(volumes, a):
    """Every work already cited for these volumes that has a local PDF, read for references to each volume."""
    rows = cited_rows()
    keys = sorted({r["key"] for r in rows if int(r["document_id"][4:6]) in volumes})
    pdfs = sorted(SOURCES.rglob("*.pdf"))
    tables = {v: volume_pages(v) for v in volumes}
    missing, total = [], 0
    for key in keys:
        files = local_files(key, pdfs)
        if not files:
            missing.append(key)
            continue
        cited = {r["document_id"] for r in rows if r["key"] == key}
        for v in volumes:
            hits = scan(files, v, tables[v], a.bare, a.context)
            new = [n for n in hits if f"cdc-{v:02d}-{n:04d}" not in cited]
            if not new:
                continue
            total += len(new)
            print(f"== {key}  vol. {v}: {len(new)} new of {len(hits)} referred to  "
                  f"({', '.join(str(f.relative_to(SOURCES)) for f in files)})")
            report(hits, v, cited, only_new=True)
    print(f"{len(keys)} works cited for vol. {', '.join(map(str, volumes))}; {len(keys) - len(missing)} with a local PDF "
          f"named by the key; {total} new references (bare numbers read both ways unless --bare)")
    print(f"no local PDF named by the key ({len(missing)}): {' '.join(missing)}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--volume", type=int, nargs="+", required=True)
    p.add_argument("--in", dest="where", help="part of the PDF's path under sources/")
    p.add_argument("--key", help="literature key: mark charters already cited from this work")
    p.add_argument("--cited", action="store_true",
                   help="read every work already cited for the volume(s) that has a local PDF (folder or file named "
                        "by its key) and list only the charters it refers to but is not cited for")
    p.add_argument("--context", type=int, default=160)
    p.add_argument("--bare", choices=("both", "page", "number"), default="both",
                   help="what a bare »CD X, 55« means in this work (default: list both)")
    a = p.parse_args()
    if a.cited:
        return sweep(a.volume, a)
    if not a.where or len(a.volume) != 1:
        raise SystemExit("give --in and one --volume, or --cited")
    volume = a.volume[0]
    files = [f for f in sorted(SOURCES.rglob("*.pdf")) if a.where.lower() in str(f.relative_to(SOURCES)).lower()]
    if not files:
        raise SystemExit(f"no PDF under sources/ matches {a.where!r}")
    cited = {r["document_id"] for r in cited_rows() if r["key"] == a.key} if a.key else set()
    hits = scan(files, volume, volume_pages(volume), a.bare, a.context)
    report(hits, volume, cited)
    print(f"{len(hits)} charters of vol. {volume} referred to in {len(files)} file(s)"
          + (f"; {len([n for n in hits if f'cdc-{volume:02d}-{n:04d}' in cited])} already cited from {a.key}" if a.key else ""))


if __name__ == "__main__":
    main()
