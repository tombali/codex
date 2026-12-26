"""Three checks of a built volume against the print, made for Vol. VII (2026-12-26). They list; nothing is changed.

  python -X utf8 pipeline/print_checks.py dots 07     rows of dots (gaps) printed in the edition that the OCR lost
  python -X utf8 pipeline/print_checks.py marks 07    charters whose footnote marks and footnotes do not agree
  python -X utf8 pipeline/print_checks.py split 07    words cut in two, and rare words one slip away from a common one

Corrections go to data/manual/ (ocr_corrections, field_text), after a look at the scan. Many of the rare words
are misprints of the edition itself, which are kept.
"""
import re
import sqlite3
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "codex.sqlite"
SUPERSCRIPT = "⁰¹²³⁴⁵⁶⁷⁸⁹"
TO_DIGITS = str.maketrans(SUPERSCRIPT, "0123456789")


def texts(volume):
    with sqlite3.connect(DB) as con:
        return con.execute("SELECT d.document_id, d.pdf_page, d.date_text, coalesce(d.footnotes, ''), t.body FROM document d "
                           "JOIN text t ON t.document_id = d.document_id AND t.kind = 'original' "
                           "WHERE d.document_id LIKE ? ORDER BY 1", (f"cdc-{volume}-%",)).fetchall()


def dotted_gaps(job):
    """(page, word before, number of dots, word after, line) for gaps between words that hold evenly spaced dots."""
    import pymupdf
    path, pages = job
    found, k = [], 2
    with pymupdf.open(path) as pdf:
        for p in pages:
            words = pdf[p - 1].get_text("words")
            if not any(len(w[4]) > 2 for w in words):
                continue
            px = pdf[p - 1].get_pixmap(dpi=72 * k, colorspace=pymupdf.csGRAY)
            s, wide, high, stride = px.samples, px.width, px.height, px.stride
            left = min(w[0] for w in words if len(w[4]) > 2)
            right = sorted(w[2] for w in words)[int(len(words) * .97)]
            rows = {}
            for w in words:
                y = (w[1] + w[3]) / 2
                rows.setdefault(next((q for q in rows if abs(q - y) < 5), y), []).append(w)
            for row in rows.values():
                row = sorted(w for w in row if w[3] - w[1] < 20)
                body = [w for w in row if any(c.isalpha() for c in w[4])]
                if not body:
                    continue
                base = sorted(w[3] for w in body)[len(body) // 2]
                top = sorted(w[1] for w in body)[len(body) // 2]
                line = [(0, left - 1, "^")] + [(w[0], w[2], w[4]) for w in row] + [(right + 1, 0, "$")]
                for a, b in zip(line, line[1:]):
                    if b[0] - a[1] < 11:
                        continue
                    ys = range(max(0, int((top - 1) * k)), min(high, int((base + 2) * k)))
                    runs, run = [], None
                    for x in range(max(0, int((a[1] + 1) * k)), min(wide, int((b[0] - 1) * k)) + 1):
                        ink = [y for y in ys if x < wide and s[y * stride + x] < 140]
                        if ink:
                            run = (run[0], x + 1, min(run[2], ink[0]), max(run[3], ink[-1])) if run else (x, x + 1, ink[0], ink[-1])
                        elif run:
                            runs.append(run)
                            run = None
                    dots = [r for r in runs if r[1] - r[0] <= 5 and r[3] - r[2] <= 5]
                    if len(dots) < 3 or len(dots) < .6 * len(runs) or max(r[3] for r in dots) - min(r[3] for r in dots) > 4:
                        continue
                    steps = sorted((d[0] + d[1] - c[0] - c[1]) / 4 for c, d in zip(dots, dots[1:]))
                    step = steps[len(steps) // 2]
                    if 3.2 <= step <= 12 and sum(.72 * step <= v <= 1.35 * step for v in steps) >= .8 * len(steps):
                        found.append((p, a[2], len(dots), b[2], " ".join(w[4] for w in row)))
    return found


def dots(volume):
    path = next((ROOT / "sources" / "primary").glob(f"cdc_vol{volume}_*.pdf"))
    rows = texts(volume)
    pages = list(range(rows[0][1], rows[-1][1] + 2))
    with ProcessPoolExecutor(6) as pool:
        found = sorted(x for part in pool.map(dotted_gaps, [(path, pages[i::6]) for i in range(6)]) for x in part)
    open_, unplaced = 0, 0
    for p, before, n, after, line in found:
        here = [r for i, r in enumerate(rows) if r[1] <= p and (i + 1 == len(rows) or rows[i + 1][1] >= p)]
        words = [w for w in line.split() if len(w) > 3]
        near = [r for r in here if sum(w in r[4] for w in words) > .6 * len(words)] if words else []
        if not near:                # notes, summaries, sheet marks
            unplaced += 1
            continue
        after_dots = re.search(r"\.(?: ?\.){2,}\s*" + re.escape(after), near[0][4]) if after != "$" else None
        before_dots = re.search(re.escape(before) + r"\s*\.(?: ?\.){2,}", near[0][4]) if before != "^" else None
        if not after_dots and not before_dots:
            open_ += 1
            print(f"{near[0][0]} p{p} {before} [{n}] {after} | {line[:100]}")
    print(f"dots: {open_} gaps in charter texts without their dots, of {len(found)} found; {unplaced} outside the texts")


def marks(volume):
    bad = 0
    for doc, _, date, notes, body in texts(volume):
        inside = Counter(m.translate(TO_DIGITS) for m in re.findall(f"[{SUPERSCRIPT}]+", f"{body} {date}"))
        printed = re.split(r"\((?:Drugi|Isti|Signum|Sign\.|Monog|Slijed)", notes)[0]
        below = Counter(re.findall(r"(?:^|(?<=[.?)«~*]\s))([1-9]\d?)(?=\s\S)", printed.translate(TO_DIGITS)))
        if inside != below:
            bad += 1
            print(f"{doc} marks {dict(inside)} notes {dict(below)} | {date} | {notes[:100]}")
    print(f"marks: {bad} charters")


def split(volume):
    with sqlite3.connect(DB) as con:
        known = Counter(w for (b,) in con.execute("SELECT body FROM text WHERE kind = 'original'") for w in re.findall(r"[a-zçę]+", b.lower()))
    cut = slips = 0
    pieces = ("", "i", "r", "ri", "l", "f", "t", "c", "e", "m", "n", "u", "in", "ni", "rn", "h", "b", "d", "s")
    for doc, _, _, _, body in texts(volume):
        words = body.split()
        for k, (x, y) in enumerate(zip(words, words[1:])):
            if re.fullmatch(r"[A-Za-zçę]+", x) and re.fullmatch(r"[a-zçę]+[.,;:]?", y):
                a, b = x.lower(), y.rstrip(".,;:")
                n = known[a + b]
                if n >= 8 and len(a + b) > 4 and (max(known[a], known[b]) < n / 4 or min(known[a], known[b]) <= 3):
                    cut += 1
                    print(f"{doc} {k} cut: {x} {y} | {' '.join(words[max(0, k - 3):k + 5])}")
        for k, x in enumerate(words):
            m = re.fullmatch(r"([a-z]{6,})[.,;:]?", x)
            if m and known[m[1]] == 1:
                w = m[1]
                n, best = max((known[c], c) for i in range(len(w)) for j in (0, 1, 2) for r in pieces for c in [w[:i] + r + w[i + j:]])
                if n >= 60:
                    slips += 1
                    print(f"{doc} {k} slip: {w} -> {best} ({n})")
    print(f"split: {cut} words cut in two, {slips} rare words one slip from a common one")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("dots", "marks", "split"):
        raise SystemExit(__doc__)
    {"dots": dots, "marks": marks, "split": split}[sys.argv[1]](sys.argv[2].zfill(2))
