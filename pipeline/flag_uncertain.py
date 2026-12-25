"""List every word and document that is doubtful or only machine-confirmed.

Usage: python pipeline/flag_uncertain.py 8 sources/primary/cdc_vol08_1301-1320.pdf
Writes data/review/uncertain_volNN.csv (regenerated; do not edit it).
Record decisions in data/manual/review_decisions.csv; see docs/review.md.
Run after ocr_correct.py.

Levels
  high  neither OCR reading supports the word, it has Cyrillic or Greek letters,
        or the document itself is in doubt
  low   one of two readings supports it, or it was corrected by rule and no
        person has confirmed it
A word without a flag is not proven right: all readings can share an error.
"""
import csv
import difflib
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

from ocr_check import BY_DOCUMENT_FROM, FIELDS_FROM_TESSERACT, ROOT, mixed_script, reading_order, run_tesseract, spans, words
from ocr_correct import MIN_ATTESTED, earlier_words
import fitz

from validate import HEADING_INSIDE, summarium

FIELDS = ("date_text", "regest_hr", "text", "source_note")
COLUMNS = ["id", "field", "position", "pdf_page", "word", "raw_word",
           "reading_general", "reading_latin", "reason", "level"]


def read_pages(pdf_path, pages, cache, languages):
    cache.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=os.cpu_count()) as pool:
        texts = pool.map(lambda n: run_tesseract(pdf_path, n, cache, languages), pages)
        return [(key, token, page) for page, text in zip(pages, texts)
                for key, token in words(text)]


def compare(layer, reading):
    """For each layer word: (supported, what the reading has instead, page)."""
    result = [(False, "", None)] * len(layer)
    matcher = difflib.SequenceMatcher(
        None, [w["key"] for w in layer], [r[0] for r in reading], autojunk=False)
    page = reading[0][2]
    for tag, a1, a2, b1, b2 in matcher.get_opcodes():
        if b1 < len(reading):
            page = reading[b1][2]
        mine = "".join(w["key"] for w in layer[a1:a2])
        same = tag == "equal" or mine == "".join(r[0] for r in reading[b1:b2])
        instead = "" if same or b2 - b1 > 4 else " ".join(r[1] for r in reading[b1:b2])
        for i in range(a1, a2):
            result[i] = (same, instead, page)
    return result


def document_flags(docs, volume, pdf_path):
    cyrillic = {d["id"] for d in docs if d["text"] and
                sum(map(mixed_script, d["text"].split())) > 0.3 * len(d["text"].split())}
    # Cyrillic that the OCR layer read as Latin letters cannot be told by its characters
    with (ROOT / "data" / "manual" / "non_latin.csv").open(encoding="utf-8", newline="") as f:
        cyrillic |= {r["id"] for r in csv.DictReader(f)}
    listed = summarium(pdf_path)
    numbers = {d["number"] for d in docs}
    with fitz.open(pdf_path) as pdf:                    # a page much narrower than the rest lost its margin
        widths = [page.rect.width for page in pdf]
    narrow = {i + 1 for i, w in enumerate(widths) if w < 0.9 * sorted(widths)[len(widths) // 2]}
    ends = {d["id"]: following["pdf_page"] for d, following in zip(docs, docs[1:])}
    for d in docs:
        reasons = [f"parser:{flag}" for flag in d["flags"] if flag != "number_ocr_mismatch"]
        if d["id"] in cyrillic:
            reasons.append("cyrillic_text_unreliable")
        if d["number"] in listed and d["year"] != listed[d["number"]]:
            reasons.append(f"year_differs_from_summarium:{listed[d['number']]}")
        if HEADING_INSIDE.search(d["text"] + " " + d["source_note"]):
            reasons.append("possible_second_document_inside")
        if d["number"] + 1 not in numbers and d["number"] < max(numbers):
            reasons.append(f"number_{d['number'] + 1}_missing_may_be_inside")
        if narrow & set(range(d["pdf_page"], ends.get(d["id"], d["pdf_page"]) + 1)):
            reasons.append("scan_page_cut_off")
        for reason in reasons:
            yield {"id": d["id"], "field": "document", "position": "", "pdf_page": d["pdf_page"],
                   "word": "", "raw_word": "", "reading_general": "", "reading_latin": "",
                   "reason": reason, "level": "high"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    volume, pdf_path = int(sys.argv[1]), Path(sys.argv[2])
    path = ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl"
    docs = [json.loads(line) for line in path.open(encoding="utf-8")]
    pages = reading_order(volume, range(docs[0]["pdf_page"], max(d["pdf_page"] for d in docs) + 2))

    fixed = {}
    corrections = ROOT / "data" / "manual" / f"ocr_corrections_vol{volume:02d}.csv"
    with corrections.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["accept"] == "1":
                fixed[r["id"], r["field"], int(r["position"])] = (r["new"], r["rule"])

    layer = []
    for d in docs:
        for field in FIELDS:
            for position, raw in enumerate(d[field].split()):
                current = fixed.get((d["id"], field, position), (raw, ""))[0]
                for key, _ in words(current):
                    layer.append({"id": d["id"], "field": field, "position": position,
                                  "word": current, "raw_word": raw, "key": key})

    cache = ROOT / "sources" / "ocr"
    readings = [read_pages(pdf_path, pages, cache / f"vol{volume:02d}", "hrv+eng"),
                read_pages(pdf_path, pages, cache / f"vol{volume:02d}_lat", "lat")]
    if volume >= BY_DOCUMENT_FROM:              # charter by charter: seconds instead of minutes
        parts = list(spans(docs, layer))
        general, latin = [], []
        with ProcessPoolExecutor() as pool:
            for target, reading in ((general, readings[0]), (latin, readings[1])):
                on_page = {}
                for word in reading:
                    on_page.setdefault(word[2], []).append(word)
                for result in pool.map(compare, (layer[a:b] for a, b, _ in parts),
                                       ([w for n in on for w in on_page.get(n, [])] for _, _, on in parts), chunksize=8):
                    target += result
    else:
        with ProcessPoolExecutor(2) as pool:    # the two alignments are independent and slow (minutes each)
            general, latin = pool.map(compare, (layer, layer), readings)
    known = set()
    if volume in FIELDS_FROM_TESSERACT:         # the Croatian fields are themselves the general reading there
        known = {k for counts in earlier_words(volume) for k, n in counts.items() if n >= MIN_ATTESTED and k.isalpha()}

    rows = []
    for word, g, l in zip(layer, general, latin):
        key = (word["id"], word["field"], word["position"])
        rule = fixed.get(key, ("", ""))[1]
        # the Latin model only counts for the Latin text, not for Croatian fields
        votes = [g[0], l[0]] if word["field"] == "text" else [g[0]]
        if volume in FIELDS_FROM_TESSERACT and word["field"] != "text":     # so ask the Latin model or the earlier volumes
            votes = [l[0] or word["key"] in known]
        if rule == "checked_on_scan":
            continue
        if mixed_script(word["word"]):
            reason, level = "foreign_letters", "high"
        elif rule:
            reason, level = f"corrected_by_rule:{rule}", "low"
        elif not any(votes):
            reason, level = "readings_disagree", "high"
        elif not all(votes):
            reason, level = "one_reading_disagrees", "low"
        else:
            continue
        rows.append({"id": key[0], "field": key[1], "position": key[2], "pdf_page": g[2],
                     "word": word["word"], "raw_word": word["raw_word"],
                     "reading_general": g[1], "reading_latin": l[1],
                     "reason": reason, "level": level})
    rows += document_flags(docs, volume, pdf_path)

    out = ROOT / "data" / "review" / f"uncertain_vol{volume:02d}.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    for level in ("high", "low"):
        chosen = [r for r in rows if r["level"] == level]
        print(level, len(chosen), "flags in", len({r["id"] for r in chosen}), "documents")
    print("document-level:", sum(r["field"] == "document" for r in rows))


if __name__ == "__main__":
    main()
