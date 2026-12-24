"""Porčić 2017: find the CDC charters it re-edits and take its texts.

Nebojša Porčić, Dokumenti srpskih srednjovekovnih vladara u dubrovačkim zbirkama: doba Nemanjića
(Belgrade 2017), local PDF in sources/secondary/porcic2017/ (never commit it).

    python -I pipeline/porcic.py list                 # entries citing Diplomatički zbornik (CDC), with pages
    python -I pipeline/porcic.py text 25.1 [--notes]  # the edited text of entry #25.1 (or 55), decoded
    python -I pipeline/porcic.py glyphs               # glyph ids of the Cyrillic font that have no letter yet

The book's Cyrillic is set in a subset font without a Unicode map: its glyph ids are mapped to letters
below (read off a sheet of the glyphs, 2026-12-10). Word spaces are not in the text layer either and are
rebuilt from the gaps between glyphs. Footnote markers and line numbers |n| are dropped; footnotes are
printed with --notes. Check every decoded text against the page image before it is used.
"""
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "sources" / "secondary" / "porcic2017" / "porcic2017.pdf"
CYR = "TimesNewRoman"            # the subset font of the Old Serbian texts

GLYPH = {
    1: "_", 48: "҃", 57: "҂", 93: "ū", 94: "ī", 95: "ā",   # titlo, thousands sign
    2: "Т", 3: "Е", 4: "К", 5: "С", 6: "А", 7: "Р", 8: "З", 9: "Л", 10: "И", 11: "М", 12: "п", 13: "о",
    14: "т", 15: "и", 16: "с", 17: "Ѣ", 18: "з", 19: "ь", 20: "в", 21: "е", 22: "л", 23: "ж", 24: "у",
    25: "а", 26: "н", 27: "к", 28: "д", 29: "х", 30: "р", 31: "В", 32: "м", 33: "Ѡ", 34: "ц", 35: "ы",
    36: "г", 37: "ѣ", 38: "ф", 39: "ѡ", 40: "ю", 41: "б", 42: "ч", 43: "Ж", 44: "Д", 45: "Б", 46: "ш",
    47: "Г", 49: "і", 50: "оу", 51: "ѥ", 52: "Х", 53: "Ѥ", 54: "П", 55: "Н", 56: "ѳ", 58: "ѕ", 75: "ђ",
    77: "У", 78: "ћ", 79: "ј", 80: "Ч", 82: "І", 83: "ѯ", 84: "њ", 85: "Ф", 86: "ъ", 87: "Ш", 88: "О",
    89: "Оу", 90: "Ю", 91: "І", 92: "ꙉ", 96: "Ц", 97: "љ", 101: "ѵ", 102: "І", 103: "я",
    105: "ѕ", 106: "ѩ",          # added 2026-12-24 (Vol. XII: #79, #80; #82.2)
}
OFFSET = 1                       # printed page = pdf page - 1
BODY = 10.5                      # body text is 11.5 pt, footnotes 9 pt, note markers 7.6 pt


def strokes(page):
    """Thin horizontal lines drawn on the page: strike-throughs (and underlines)."""
    found = []
    for path in page.get_drawings():
        for item in path["items"]:
            if item[0] == "l" and abs(item[1].y - item[2].y) < 0.5:
                found.append((min(item[1].x, item[2].x), max(item[1].x, item[2].x), item[1].y))
            elif item[0] == "re" and item[1].height < 1.5 and item[1].width > 2:
                found.append((item[1].x0, item[1].x1, (item[1].y0 + item[1].y1) / 2))
    return found


def lines_of(page):
    r"""The page's lines as (y, size, text), word spaces rebuilt, the Cyrillic font decoded.

    Superscript words (interlinear additions) are put between \ and /, struck-through ones
    (cancelled in the source) between [[ and ]]; footnote markers are dropped.
    """
    lines, chars = strokes(page), []
    for span in page.get_texttrace():
        if span["font"] == "Calibri":    # the footnote rule
            continue
        for code, gid, origin, bbox in span["chars"]:
            if span["font"] == CYR:
                ch = GLYPH.get(gid, f"⟨{gid}⟩")
            elif span["font"] == "RomanCyrillicStd" and gid == 1:
                ch = "ꙉ"                # djerv
            elif code == 65533:
                ch = f"⟨{span['font'][:3]}{gid}⟩"
            else:
                ch = chr(code)
            x0, y0, x1, y1 = bbox
            mid = (x0 + x1) / 2
            struck = ch.strip() and any(a <= mid <= b and y0 + 0.3 * (y1 - y0) <= y <= y1 - 0.3 * (y1 - y0)
                                        for a, b, y in lines)
            chars.append((round(origin[1]), x0, x1, span["size"], ch, bool(struck)))
    rows = {}
    for c in sorted(chars, key=lambda c: -c[3]):   # body text first, then superscripts join its line
        key = next((y for y in rows if 0 <= y - c[0] <= 6 and c[3] < BODY), None)
        if key is None:
            key = next((y for y in rows if abs(y - c[0]) <= 1), c[0])
        rows.setdefault(key, []).append(c)
    out = []
    for y in sorted(rows):
        row = sorted(rows[y], key=lambda c: c[1])
        size = max(c[3] for c in row)
        runs = []                        # runs of body-size and of small (superscript) characters
        for c in row:
            small = c[3] < 8.5 and size >= BODY
            if small and c[4].isdigit():
                continue                 # footnote marker (the Latin texts use Roman numerals)
            if runs and runs[-1][0] == small:
                runs[-1][1].append(c)
            else:
                runs.append((small, [c]))
        text, right, cut = "", None, False
        for small, run in runs:
            letters = sum(c[4].isalpha() for c in run)
            mark = small and (letters > 2 or any(c[4] == " " for c in run))
            if right is not None and run[0][1] - right > 0.18 * run[0][3] and not text.endswith(" "):
                text += " "
            text += "\\" if mark else ""
            prev = None
            for _, x0, x1, sz, ch, struck in run:
                if prev is not None and x0 - prev > 0.18 * sz and not text.endswith(" ") and ch != " ":
                    text += " "
                if struck != cut:
                    text = (text.rstrip() + " ") if struck and text else text.rstrip()
                    text += "[[" if struck else "]] "
                    cut = struck
                text += ch
                prev = right = x1
            text = text.rstrip() + "/" if mark else text
        text += "]]" if cut else ""
        out.append((y, size, re.sub(r"  +", " ", text).strip()))
    return out


def body_lines(doc, first, last):
    """Body text of pdf pages first..last (1-based), without headers, footers and footnotes."""
    lines, notes, pages = [], [], []
    for n in range(first, last + 1):
        page_lines = lines_of(doc[n - 1])
        for y, size, text in page_lines:
            if not text or "balkaninstitut" in text or re.fullmatch(r"\d{1,3}", text):
                continue
            if re.match(r"(ДОКУМЕНТИ У ДУБРОВАЧКИМ|НЕБОЈША ПОРЧИЋ)", text):
                continue
            if size >= BODY:
                lines.append(text)
                pages.append(n)
            else:
                notes.append(text)
    return lines, notes, pages


def entries(doc):
    """Entry number -> (first pdf page, last pdf page), from the headings."""
    found = []
    title = r"(?:Повеља|Писмо|Уговор|Запис|Изјава|Заклетва|Одлука|Признаница|Потврда|Наредба|Кнез)"
    for i, page in enumerate(doc):
        if i < 120:                  # the introduction has numbered sections of its own
            continue
        for m in re.finditer(rf"(?m)^\s*(\d{{1,3}})\. (?={title})", page.get_text()):
            n = int(m.group(1))
            # skip cross-references; the second part of the book starts again at 201
            if not found or 0 < n - found[-1][0] <= 3 or (found[-1][0] < 200 < n < 205):
                found.append((n, i + 1))
    return {n: (p, found[k + 1][1] if k + 1 < len(found) else p) for k, (n, p) in enumerate(found)}


def cmd_list(doc):
    roman = str.maketrans("ХІ", "XI")
    for n, (a, b) in entries(doc).items():
        text = " ".join(doc[i].get_text() for i in range(a - 1, b))
        text = re.sub(r"-\s*\n", "", text).replace("\n", " ")
        start = re.search(rf"(?<![\d.]){n}\. [А-Я]", text)
        stop = re.search(rf"(?<![\d.]){n + 1}\. [А-Я]", text)
        part = text[start.start() if start else 0:stop.start() if stop else len(text)]
        part = part.split("ЛИТЕРАТУРА")[0]
        for m in re.finditer(r"Diplomati\w* zbornik\s+([IVXLХІ]+)\s*,?\s*(\d[^;]*)", part):
            print(f"no. {n}\tpdf {a}-{b}\tCDC {m.group(1).translate(roman)}, {m.group(2).strip().rstrip('.')[:60]}")


HEAD = re.compile(r"^ТЕКСТ(ОВИ)?\b[^:]*:$")              # "ТЕКСТ:", "ТЕКСТОВИ #57.1, #58.1 ...:"
STOP = re.compile(r"^(НАЗИВ ДОКУМЕНТА|ПОМЕНУТИ ДОКУМЕНТИ|Стр\. \d|ТЕКСТ|✳)")


def clean(text):
    text = re.sub(r"(\w)- (?=\w)", r"\1", text)          # hyphen at a line end
    text = re.sub(r"\|fol\. [^|]*\|", " ", text)          # folio marks
    # line numbers |2| and section marks ||: inside a word they join it, between words they are a space
    text = re.sub(r"\s*(\|\d+\||\|\|)\s*", lambda m: " " if m.group(0) != m.group(1) else "", text)
    text = re.sub(r"\]\] \[\[", " ", text)               # one cancelled passage, not word by word
    text = re.sub(r" ?\\\]\]", "]] \\\\", text)            # an insertion begins right after a cancellation
    return re.sub(r"\s+", " ", text).strip()


def texts(doc, entry):
    """[(heading, text, printed pages)] of an entry, and the footnotes of its pages."""
    a, b = entries(doc)[entry]
    lines, notes, pages = body_lines(doc, a, b + 1)
    first = next(i for i, t in enumerate(lines) if re.match(rf"{entry}\. [А-Я]", t))
    last = next((i for i, t in enumerate(lines) if i > first and re.match(rf"{entry + 1}\. [А-Я]", t)), len(lines))
    lines, pages, found, i = lines[first:last], pages[first:last], [], 0
    while i < len(lines):
        if HEAD.match(lines[i]):
            body, j = [], i + 1
            while j < len(lines) and not STOP.match(lines[j]):
                body.append(lines[j])
                j += 1
            p, q = pages[i + 1] - OFFSET, pages[j - 1] - OFFSET
            found.append((lines[i], clean(" ".join(body)), f"{p}" if p == q else f"{p}–{q}"))
            i = j
        else:
            i += 1
    return found, notes


def cmd_text(doc, number, with_notes):
    entry = int(number.split(".")[0])
    found, notes = texts(doc, entry)
    if "." in number:
        found = [f for f in found if re.search(rf"#{re.escape(number)}\b", f[0])]
    if not found:
        sys.exit(f"no text #{number}")
    for head, text, pages in found:
        print(f"== {head} (p. {pages})\n{text}")
    if with_notes:
        print("\n-- footnotes on these pages --")
        print("\n".join(notes))


def cmd_glyphs(doc):
    seen = {}
    for page in doc:
        for span in page.get_texttrace():
            if span["font"] == CYR:
                for c in span["chars"]:
                    if c[1] not in GLYPH:
                        seen.setdefault(c[1], page.number + 1)
    for gid, page in sorted(seen.items()):
        print(f"glyph {gid}: first on pdf p. {page}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if not args or not PDF.exists():
        sys.exit(__doc__)
    doc = pymupdf.open(PDF)
    if args[0] == "list":
        cmd_list(doc)
    elif args[0] == "text" and len(args) > 1:
        cmd_text(doc, args[1], "--notes" in args)
    elif args[0] == "glyphs":
        cmd_glyphs(doc)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
