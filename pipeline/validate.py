"""Sequence checks on the split volumes. Reports; never changes data.

Usage: python pipeline/validate.py
"""
import csv
import importlib
import json
import re
import sqlite3
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import summaries

ROOT = Path(__file__).resolve().parent.parent
SKIPPED_NUMBERS = importlib.import_module("01_split").SKIPPED_NUMBERS   # numbers the print passes over
HEADING_INSIDE = re.compile(
    r"\b1[23]\d\d, \d{1,2}\. (?:januara|februara|marta|aprila|maja|juna|jula|"
    r"augusta|septembra|oktobra|novembra|decembra)\b")


def summarium(pdf_path):
    """number -> year from the volume's own Latin SUMMARIUM (an independent list)."""
    import fitz
    entries, inside, last = {}, False, 0
    with fitz.open(pdf_path) as pdf:
        for page in pdf:
            text = page.get_text()
            inside = inside or bool(re.search(r"(?m)^(?:S ?U(?: ?[\w/]){4,}|su/\S{4,}|SU/\S{4,})[ .]*$", text))
            if inside:
                for n, year in re.findall(r"(?m)^(\d{1,3})[.\-] ?(1[23]\d\d)\b", text):
                    # the list runs in order, so a jump is a misread figure (164 read as 464)
                    if last < int(n) <= last + 20:
                        entries[int(n)], last = int(year), int(n)
    return entries


def check_quotes():
    """Hand-made lists quote the text: every quotation must still be found in it."""
    db = ROOT / "db" / "codex.sqlite"
    if not db.exists():
        return
    con = sqlite3.connect(db)
    for label, kind, sql in (
            ("places in the texts", "original", "SELECT document_id, as_printed FROM place_mention WHERE source='text'"),
            ("places in the editor's notes", "footnotes", "SELECT document_id, as_printed FROM place_mention WHERE source='footnotes'"),
            ("places in the summaries", "regest_hr", "SELECT document_id, as_printed FROM place_mention WHERE source='regest'"),
            ("boundary steps", "original", "SELECT document_id, latin FROM boundary_step"),
            ("prices", "original", "SELECT document_id, quote FROM price"),
            ("people", "original", "SELECT document_id, quote FROM person_mention")):
        bodies = {k: " ".join(v.split()) for k, v in con.execute(
            "SELECT document_id, footnotes FROM document" if kind == "footnotes"
            else "SELECT document_id, body FROM text WHERE kind=?", () if kind == "footnotes" else (kind,))}
        rows = con.execute(sql).fetchall()
        lost = [(k, quote) for k, quote in rows if quote not in bodies.get(k, "")]
        print(f"{label}: {len(rows)} quotations, not found in the text: {lost}")
    # a charter cannot confirm, copy, quote or answer one that is dated later
    # (one dated as a range is stored by its first day, so it is left out)
    backwards = con.execute("""SELECT l.document_id, l.target_id FROM charter_link l
        JOIN document a ON a.document_id = l.document_id JOIN document b ON b.document_id = l.target_id
        WHERE l.kind IN ('confirms','copies','quotes','answers') AND a.month IS NOT NULL AND b.month IS NOT NULL
        AND a.date_text NOT LIKE '%—%'
        AND printf('%04d%02d%02d', a.year, a.month, IFNULL(a.day, 31)) < printf('%04d%02d%02d', b.year, b.month, IFNULL(b.day, 1))
        """).fetchall()
    # the same text printed twice should carry one date
    twins = con.execute("""SELECT l.document_id, l.target_id FROM charter_link l
        JOIN document a ON a.document_id = l.document_id JOIN document b ON b.document_id = l.target_id
        WHERE l.kind = 'same' AND (a.year IS NOT b.year OR a.month IS NOT b.month OR a.day IS NOT b.day)""").fetchall()
    total = con.execute("SELECT COUNT(*) FROM charter_link").fetchone()[0]
    print(f"charter links: {total}; dated before their target: {backwards}; double printings with two dates: {twins}")
    # a date override replaces year, month and day together: a date line with a year and an empty year loses it (XIII/132)
    yearless = [r["id"] for r in csv.DictReader(open(ROOT / "data" / "manual" / "document_overrides.csv", encoding="utf-8"))
                if not r["year"] and re.match(r"\s*1[1-5]\d\d\b", r["date_text"])]
    print(f"date overrides with a year in the date line but none stored: {yearless}")
    # footnotes are the editor's Croatian: a run of Latin there is usually charter text lost at a page foot
    # (not for a charter with a newer edition: its footnotes are then that edition's notes, which quote readings)
    latin = re.compile(r"\b(?:et|quod|nos|nostri|eiusdem|dicti|cum|pro|sunt|quam|suis|ecclesie)\b")
    lost = [k[4:] for k, v in con.execute(
                "SELECT document_id, footnotes FROM document WHERE document_id NOT IN (SELECT document_id FROM edition_text)")
            if len(latin.findall(v or "")) >= 4]
    print(f"footnotes with a run of Latin (look at the page): {lost}")
    texts = summaries.texts(con)
    made = summaries.rows()
    print(f"summaries: {len(made)}; missing: {sorted(set(texts) - set(made))}; charter text changed since: "
          f"{sorted(k for k, r in made.items() if summaries.sha(texts[k]) != r['text_sha'])}")
    con.close()


def check_flags():
    """Open document flags the site cannot put in words, and flags left open on what is settled."""
    db = ROOT / "db" / "codex.sqlite"
    if not db.exists():
        return
    con = sqlite3.connect(db)
    script = (ROOT / "web" / "js" / "charter.js").read_text(encoding="utf-8")
    worded = [re.compile(p) for p in re.findall(r'\[/(\^[^/]+)/, "d_\w+"\]', script)]
    if not worded:
        raise SystemExit("no wordings of doubts found in web/js/charter.js (DOUBTS): the check reads them there")
    flags = con.execute("SELECT document_id, reason FROM text_flag WHERE field='document' AND status='open'").fetchall()
    wordless = [(k[4:], reason) for k, reason in flags if not any(p.match(reason) for p in worded)]
    print(f"flags without wording on the site: {wordless}")
    # what a flag says is missing is there now, or the date it doubts was judged in date_checks.csv
    stale = con.execute("""SELECT substr(f.document_id, 5), f.field, f.reason FROM text_flag f
        JOIN document d ON d.document_id = f.document_id LEFT JOIN date_check c ON c.document_id = f.document_id
        WHERE f.status = 'open' AND (
            f.reason = 'parser:no_year' AND d.year IS NOT NULL
            OR f.reason = 'parser:no_date_line' AND IFNULL(d.date_text, '') <> ''
            OR f.reason = 'parser:no_source_note' AND IFNULL(d.source_note, '') <> ''
            OR f.reason = 'parser:no_regest' AND EXISTS (SELECT 1 FROM text t WHERE t.document_id = d.document_id
                                                         AND t.kind = 'regest_hr' AND t.body <> '')
            OR f.reason LIKE 'year_differs%' AND c.status IN ('corrected', 'confirmed'))""").fetchall()
    dated = {r["id"] for r in csv.DictReader(open(ROOT / "data" / "manual" / "document_overrides.csv", encoding="utf-8"))
             if r["date_text"]}
    stale += [(k[4:], "date_text", reason) for k, reason in con.execute(
        "SELECT DISTINCT document_id, reason FROM text_flag WHERE field='date_text' AND status='open'") if k in dated]
    print(f"flags open on what is settled: {stale}")
    con.close()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    # the slow part is reading the PDFs, one per volume and independent of each other
    split = [re.search(r"vol\d+", p.name).group(0) for p in (ROOT / "data" / "documents").glob("*.jsonl")]
    pdfs = [p for name in split for p in (ROOT / "sources" / "primary").glob(f"cdc_{name}_*.pdf")]
    with ProcessPoolExecutor(4) as pool:
        lists = dict(zip(pdfs, pool.map(summarium, pdfs)))
    for path in sorted((ROOT / "data" / "documents").glob("*.jsonl")):
        docs = [json.loads(line) for line in path.open(encoding="utf-8")]
        numbers = [d["number"] for d in docs]
        volume = int(re.search(r"vol(\d+)", path.name).group(1))
        skipped = SKIPPED_NUMBERS.get(volume, set())
        gaps = sorted(set(range(1, max(numbers) + 1)) - set(numbers) - skipped)
        backwards = [d["number"] for p, d in zip(docs, docs[1:])
                     if p["year"] and d["year"] and d["year"] < p["year"]]
        merged = [d["number"] for d in docs
                  if HEADING_INSIDE.search(d["text"] + " " + d["source_note"])]
        longest = sorted(docs, key=lambda d: -len(d["text"]))[:5]
        print(path.name)
        print(f"  documents {len(docs)}, highest number {max(numbers)}")
        print(f"  duplicate numbers {len(numbers) - len(set(numbers))}")
        print(f"  missing numbers {len(gaps)}: {gaps}" + (f"; never printed: {sorted(skipped)}" if skipped else ""))
        print(f"  year goes backwards at: {backwards}")
        print(f"  possible second heading inside: {merged}")
        for pdf_path in (p for p in pdfs if p.name.startswith(f"cdc_vol{volume:02d}_")):
            listed = lists[pdf_path]
            by_number = {d["number"]: d for d in docs}
            both = [n for n in listed if n in by_number]
            differ = [n for n in both if by_number[n]["year"] != listed[n]]
            print(f"  summarium: {len(listed)} entries read, {len(both)} matched by number, "
                  f"{len(both) - len(differ)} with the same year; differ: {differ}")
        print("  longest:", [(d["number"], d["pdf_page"], len(d["text"])) for d in longest])
    check_quotes()
    check_flags()


if __name__ == "__main__":
    main()
