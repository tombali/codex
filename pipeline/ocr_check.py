"""Check the PDF's text layer against a second, independent OCR (Tesseract).

Reports disagreements; never changes data.

Usage: python pipeline/ocr_check.py 8 sources/primary/cdc_vol08_1301-1320.pdf
Writes
  sources/ocr/volNN/pNNNN.txt     Tesseract output per page (local cache)
  data/review/ocr_volNN.csv       every disagreement, with context
  data/review/ocr_volNN_docs.csv  disagreement rate per document
Needs PyMuPDF, Tesseract, and hrv + eng models in tools/tessdata.
"""
import csv
import difflib
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
TESSDATA = ROOT / "tools" / "tessdata"
TESSERACT = shutil.which("tesseract") or r"C:\Program Files\Tesseract-OCR\tesseract.exe"
LANGUAGES = "hrv+eng"  # the Latin model is used separately by ocr_correct.py


def words(text):
    """(comparison key, word as read), with line-end hyphenation undone."""
    text = re.sub(r"[-\u00ad]\s*\n\s*", "", text.replace("\u00ad", ""))
    result = []
    for token in text.split():
        key = re.sub(r"[\W_]", "", unicodedata.normalize("NFC", token)).casefold()
        if key:
            result.append((key, token))
    return result


def mixed_script(token):
    return bool(re.search(r"[\u0370-\u03ff\u0400-\u04ff]", token))


def run_tesseract(pdf_path, number, cache, languages=LANGUAGES):
    target = cache / f"p{number:04d}.txt"
    if not target.exists():
        with fitz.open(pdf_path) as pdf, tempfile.TemporaryDirectory() as work:
            image = Path(work) / "page.png"
            pdf[number - 1].get_pixmap(dpi=300, colorspace=fitz.csGRAY).save(image)
            done = subprocess.run(
                [TESSERACT, str(image), "stdout", "--tessdata-dir", str(TESSDATA),
                 "-l", languages, "--psm", "4"],
                capture_output=True, check=True,
                env={**os.environ, "OMP_THREAD_LIMIT": "1"})
        target.write_bytes(done.stdout)
    return target.read_text(encoding="utf-8")


def compare(layer, second):
    """Yield (index in layer, layer words, tesseract words) where they differ."""
    matcher = difflib.SequenceMatcher(
        None, [k for k, _ in layer], [k for k, _ in second], autojunk=False)
    for tag, a1, a2, b1, b2 in matcher.get_opcodes():
        if tag != "equal":
            yield a1, layer[a1:a2], second[b1:b2]


def differing(layer, second):
    return list(compare(layer, second))


FIELDS_FROM_TESSERACT = {15}     # its Croatian fields are the general reading itself (see 01_split.SET_OF_1934)
BY_DOCUMENT_FROM = 15       # VIII-XIV were aligned as one stream; their stored results are not to change


def by_document(volume):
    """Aligned charter by charter (seconds instead of minutes): from XV, and I-VII, which were done after XVIII."""
    return volume >= BY_DOCUMENT_FROM or volume < 8


def spans(docs, layer):
    """Per charter: (first and last+1 index in `layer`, the PDF pages it can stand on). `layer` runs in document order."""
    last = {d["id"]: following["pdf_page"] for d, following in zip(docs, docs[1:])}
    first = {d["id"]: d["pdf_page"] for d in docs}
    start = 0
    for i in range(1, len(layer) + 1):
        if i == len(layer) or layer[i]["id"] != layer[start]["id"]:
            key = layer[start]["id"]
            yield start, i, range(first[key], last.get(key, first[key] + 2) + 1)
            start = i


def reading_order(volume, pages):
    """The PDF pages in printed order, with the pages the splitter knows to be swapped put right."""
    swapped = importlib.import_module("01_split").SWAPPED_PAGES.get(volume, {})
    return [swapped.get(n, n) for n in pages]


def main():
    volume, pdf_path = int(sys.argv[1]), Path(sys.argv[2])
    cache = ROOT / "sources" / "ocr" / f"vol{volume:02d}"
    cache.mkdir(parents=True, exist_ok=True)
    path = ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl"
    docs = [json.loads(line) for line in path.open(encoding="utf-8")]
    pages = reading_order(volume, range(docs[0]["pdf_page"], max(d["pdf_page"] for d in docs) + 2))

    with ThreadPoolExecutor(max_workers=os.cpu_count()) as pool:
        second = dict(zip(pages, pool.map(
            lambda n: run_tesseract(pdf_path, n, cache), pages)))

    # One long word stream per source, so documents can run across pages.
    other = [w for n in pages for w in words(second[n])]
    layer, owner = [], []
    for d in docs:
        for field in ("date_text", "regest_hr", "text", "source_note"):
            for word in words(d[field]):
                layer.append(word)
                owner.append((d, field))

    if by_document(volume):              # charter by charter, in parallel: seconds instead of minutes
        parts = list(spans(docs, [{"id": d["id"]} for d, _ in owner]))
        on_page = {n: words(second[n]) for n in pages}
        with ProcessPoolExecutor() as pool:
            results = list(pool.map(differing, (layer[a:b] for a, b, _ in parts),
                                    ([w for n in on for w in on_page.get(n, [])] for _, _, on in parts), chunksize=8))
        found = [(a + i, mine, theirs) for (a, _, _), rows in zip(parts, results) for i, mine, theirs in rows]
    else:
        found = compare(layer, other)

    differences, per_doc = [], {}
    for start, mine, theirs in found:
        if not mine:
            continue  # text only Tesseract saw: page heads, footnotes, margins
        if "".join(k for k, _ in mine) == "".join(k for k, _ in theirs):
            continue  # same letters, spaced differently
        d, field = owner[start]
        per_doc[d["id"]] = per_doc.get(d["id"], 0) + len(mine)
        context = " ".join(w for _, w in layer[max(0, start - 4):start + len(mine) + 4])
        differences.append({
            "id": d["id"], "pdf_page": d["pdf_page"], "field": field,
            "pdf_text": " ".join(w for _, w in mine),
            "tesseract": " ".join(w for _, w in theirs),
            "mixed_script": int(any(mixed_script(w) for _, w in mine)),
            "context": context,
        })

    review = ROOT / "data" / "review"
    review.mkdir(parents=True, exist_ok=True)
    totals = {}
    for d, _ in owner:
        totals[d["id"]] = totals.get(d["id"], 0) + 1
    rows = sorted(({"id": i, "words": n, "disputed": per_doc.get(i, 0),
                    "share": round(per_doc.get(i, 0) / n, 3)} for i, n in totals.items()),
                  key=lambda r: -r["share"])
    for name, data in ((f"ocr_vol{volume:02d}.csv", differences),
                       (f"ocr_vol{volume:02d}_docs.csv", rows)):
        with (review / name).open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(data)

    disputed = sum(per_doc.values())
    print(f"{len(layer)} words compared, {disputed} disputed "
          f"({100 * disputed / len(layer):.1f}%), {len(differences)} places")
    print("with Cyrillic or Greek letters:", sum(d["mixed_script"] for d in differences))
    for field in ("date_text", "regest_hr", "text", "source_note"):
        total = sum(1 for _, f in owner if f == field)
        bad = sum(len(d["pdf_text"].split()) for d in differences if d["field"] == field)
        print(f"  {field}: {100 * bad / total:.1f}% of {total} words")
    print("documents with over 10% disputed:", sum(r["share"] > 0.1 for r in rows))


if __name__ == "__main__":
    main()
