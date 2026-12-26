"""Search the local PDFs (sources/) for words, with the page number and some context.

    python -I pipeline/pdfgrep.py "Wyhel|Cossia" [--in anjou18] [--context 400] [--max 30]

PATTERN is a regular expression, case ignored; whitespace in the PDF is folded to single spaces.
--in limits the search to files or folders under sources/secondary whose path contains that text
(may be given more than once). The text of each PDF is cached in sources/.textcache (local, never
committed), so later searches are fast. Downloaded PDFs are data: run this with python -I.

Pages without a text layer (scans) are read with Tesseract (Croatian, Latin and English models in
tools/tessdata) the first time, in parallel, and cached with the rest; their hits are marked (OCR).
OCR text is a first reading only: check a passage on the page image before citing it.
--no-ocr skips that step.
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
import json
import re
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
CACHE = SOURCES / ".textcache"
TESSDATA = ROOT / "tools" / "tessdata"
TESSERACT = shutil.which("tesseract") or r"C:\Program Files\Tesseract-OCR\tesseract.exe"
EMPTY = 20          # a page with fewer characters than this has no usable text layer


def unusable(text):
    """No usable text layer: almost empty, mostly non-letters (a font without a Unicode map), or a long page
    of mostly capitals (a font whose codes are shifted: »Primljeno« comes out as »-NEIHFAJK«, Halász 2009)."""
    chars = text.replace(" ", "")
    letters = [c for c in chars if c.isalpha()]
    return (len(chars) < EMPTY or len(letters) < 0.5 * len(chars)
            or len(letters) >= 300 and sum(c.isupper() for c in letters) > 0.6 * len(letters)
            or len(letters) >= 300 and sum(c.isascii() for c in letters) < 0.5 * len(letters))   # »ŗřǯȱ«: same fault


def ocr_page(pdf, index):
    """Tesseract's reading of one page (0-based index), whitespace folded."""
    import pymupdf
    with pymupdf.open(pdf) as doc, tempfile.TemporaryDirectory() as work:
        image = Path(work) / "page.png"
        doc[index].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY).save(image)
        done = subprocess.run([TESSERACT, str(image), "stdout", "--tessdata-dir", str(TESSDATA),
                               "-l", "hrv+lat+eng", "--psm", "4"], capture_output=True,
                              env={**os.environ, "OMP_THREAD_LIMIT": "1"})
    return " ".join(done.stdout.decode("utf-8", "replace").split())


def pages(pdf, ocr=True):
    """(text of each page, indexes of OCR'd pages), from the cache when the file has not changed."""
    stat = pdf.stat()
    key = hashlib.sha1(f"{pdf}|{stat.st_size}|{stat.st_mtime_ns}".encode()).hexdigest()
    cached = CACHE / f"{key}.json"
    data = json.loads(cached.read_text(encoding="utf-8")) if cached.exists() else None
    if isinstance(data, list):                  # older cache: text layer only
        data = {"pages": data, "ocr": []}
    if data is None:
        warnings.filterwarnings("ignore")
        import pymupdf
        try:
            with pymupdf.open(pdf) as doc:
                text = [" ".join(p.get_text().split()) for p in doc]
        except Exception as e:                  # a damaged or encrypted file: say so and go on
            print(f"!! {pdf.relative_to(SOURCES)}: {e}", file=sys.stderr)
            text = []
        data = {"pages": text, "ocr": []}
        CACHE.mkdir(exist_ok=True)
        cached.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    todo = [i for i, t in enumerate(data["pages"]) if unusable(t) and i not in data["ocr"]]
    if ocr and todo and Path(TESSERACT).exists():
        print(f".. OCR of {len(todo)} pages: {pdf.relative_to(SOURCES)}", file=sys.stderr)
        with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) - 1)) as pool:
            for i, t in zip(todo, pool.map(lambda i: ocr_page(pdf, i), todo)):
                data["pages"][i] = t
        data["ocr"] = sorted(set(data["ocr"]) | set(todo))
        cached.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data["pages"], set(data["ocr"])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pattern")
    p.add_argument("--in", dest="where", action="append", default=[])
    p.add_argument("--context", type=int, default=300)
    p.add_argument("--max", type=int, default=40, help="most hits shown (default 40)")
    p.add_argument("--no-ocr", action="store_true", help="do not OCR pages without a text layer")
    a = p.parse_args()
    pattern = re.compile(a.pattern, re.I)
    files = sorted(SOURCES.rglob("*.pdf"))
    if a.where:
        files = [f for f in files if any(w.lower() in str(f.relative_to(SOURCES)).lower() for w in a.where)]
    if not files:
        raise SystemExit("no PDF to search: is sources/ there, and the --in folder spelled right?")
    if not a.no_ocr and not Path(TESSERACT).exists():
        print(f"!! no Tesseract at {TESSERACT}: pages without a text layer are not searched", file=sys.stderr)
    shown = 0
    for pdf in files:
        texts, ocred = pages(pdf, ocr=not a.no_ocr)
        for number, text in enumerate(texts, 1):
            last = -1
            for m in pattern.finditer(text):
                if m.start() < last:            # inside the context already printed
                    continue
                s, e = max(0, m.start() - a.context), min(len(text), m.end() + a.context)
                mark = " (OCR)" if number - 1 in ocred else ""
                print(f"--- {pdf.relative_to(SOURCES)} p.{number}{mark}: {text[s:e]}")
                last, shown = e, shown + 1
                if shown >= a.max:
                    print(f"(stopped at {a.max} hits; use --max or --in)")
                    return
    print(f"{shown} hits in {len(files)} files")


if __name__ == "__main__":
    main()
