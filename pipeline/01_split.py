"""Split one CDC volume (PDF with text layer) into documents.

Uses the printed typography: bold number, larger date line, italic Croatian
summary, roman text, italic source note, small footnotes.

Usage: python pipeline/01_split.py 8 sources/primary/cdc_vol08_1301-1320.pdf
Writes data/documents/cdc_vol08.jsonl (text exactly as in the PDF's OCR layer; in Vol. XV the italic and
date lines are read by Tesseract instead, and the printed angle brackets and semicolons are restored, see SET_OF_1934).
Needs PyMuPDF; Tesseract for Vol. XV.
"""
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
# PDF pages scanned out of printed order, per volume: each maps to the page read in its place.
# Vol. X: printed p. 157 is PDF p. 169 and p. 158 is PDF p. 168 (found by the cut in X/102).
SWAPPED_PAGES = {10: {168: 169, 169: 168}}
# Blank on the scan, but the text layer repeats another page (XI p. 645: the end of no. 417).
# XVII p. 54: the errata leaf, bound between printed pp. 46 and 47 (p. 55 is its empty back).
# VII p. 421: the title of the additions (»DODATAK. Naknadno nadjene listine …«).
BLANK_PAGES = {7: {421}, 11: {645}, 17: {54, 55}}
# PDF page minus printed page where it is not the volume's usual one: PDF pages below the first number have the second.
EARLY_OFFSET = {17: (54, 7), 18: (117, 14)}
# From Vol. XII on, numbers printed at body size are taken when they continue the sequence (see is_number_line);
# VIII–XI are split without it, so that their corrections (tied to word positions) stay valid.
SMALL_NUMBERS_FROM = 12
# Vol. VII is printed like VIII, but the text layer gives half its pages body text of 9.0 pt: with the fixed 9.5 pt limit
# the lower part of those pages goes to the footnotes (20,000 words). It takes the rules of XII and XIII for small print,
# leaves the printer's sheet marks out, and gives a last line »(Signum not.)« above the source note back to the text.
RELATIVE_SMALL_PRINT = {7}
# Headings on the scan that the text layer lacks: PDF page -> (number, date line), read on the page image.
# They start a document before the page's first line. XII/102 (p. 155): »102.« and »1352.« are not in the layer.
LOST_HEADINGS = {12: {155: ("102.", "1352.")}}
# Printed pages missing from the scan: after this PDF page come these charters, of which only the Summarium speaks:
# (number, printed page, date line made from the Summarium, its Latin entry). XVIII: printed pp. 103-108 are not in the
# DiZbi PDF (p. 102 is PDF p. 116, p. 109 is PDF p. 117), so the end of no. 73 and all of 74-76 are lost.
LOST_PAGES = {18: {116: [
    (74, 104, "1396. 30. ožujka. U Zagrebu.", "Iohannes episcopus Zagrabiensis litteras Ladislavi, locumtenentis sui dd. 5. ianuarii 1396. quibus Stephano, filio Fabiani et fratribus eiusdem villa Stephanovcz adiudicatur, confirmat."),
    (75, 104, "1396. 12. travnja. U Zagrebu.", "Martinus Ders vicebanus, litem inter cives civitatis de Lippa et nobiles generationales de Dobra, possessionis Babina Goricha causa motam, iudicat."),
    (76, 107, "1396. 14. travnja. U Splitu.", "Capitulum ecclesiae Spalatensis ad rogatum Bellotae Maroievich civis Pagensis, litteras privilegiales Ludovici regis 1376., 23. octobris datas libertates civitatis Pagi continentes transcribit."),
]}}
# Number and date lines the text layer garbles or lacks, read on the page image: PDF page -> {height of the line: text}.
# A line within 4 pt of that height is replaced by the reading; "" drops a speck taken for a number.
READ_LINES = {7: {114: {64: "prestamus assensum dictasque concessionem, donationem et confirma-"}}, 14: {
    15: {177: "2."}, 34: {443: "11."},      # printed »12.«, twice (pp. 22 and 24); the sequence and the Summarium have 11
    87: {221: "47."}, 92: {84: "51."}, 109: {64: "58."},
    115: {161: "61.", 190: "1367. 24. novembra. U Rimu. (Rome)."},
    119: {96: "1367.", 248: "66."},
    122: {172: "70."}, 123: {73: "71."}, 128: {224: "75."},
    159: {73: "96.", 96: "1368. 3. jula. U Križevcima. (In Crisio)."},
    160: {67: "97.", 97: "1368. 13. jula. Zólyom. (Zolii).",
          350: "98.", 371: "1368. 14. jula. Montfaucon. (Apud Montemflasconem)."},
    192: {58: "124."},
    202: {435: "Bez datuma, zato se prilaže iza najmlađe listine u Polihoriju."},
    203: {82: "136."}, 211: {80: "143."}, 226: {303: "153."},
    238: {80: "161."}, 239: {380: "163.", 398: "1370. 5. januara. U Zagrebu. (Zagrabie)."}, 241: {77: "165."},
    250: {224: "172.", 410: "173.", 429: "1370. 10. marta. (U Pečuhu)."}, 251: {375: "174."},
    309: {63: "216."}, 322: {81: "227."}, 351: {420: "252."}, 361: {82: "261."}, 392: {243: "283."},
    397: {469: "285.", 488: "1371. 18. novembra. U Glogovnici. (In Glogoncha)."},
    433: {269: "1372. 15. juna. U Zagrebu. (Zagrabie)."},
    466: {186: "334."}, 467: {455: "336."}, 469: {75: "338."}, 470: {124: "339."},
    471: {256: "340.", 284: "1372. 2. novembra. (U Zagrebu)."},
    474: {66: "342.", 87: "1372. 3. novembra. Avignon. (Avinione)."},
    562: {60: "427."},
}, 15: {
    175: {459: "123."}, 179: {77: "126.", 94: "1375."}, 337: {89: "232."},
}, 16: {
    43: {277: "1379. 26. lipnja. (U Dubrovniku)."}, 467: {201: "1384. 4. travnja. U Senju."},
    91: {112: "70."}, 92: {294: "1380. 17. travnja. U Križevcima."}, 231: {227: "1381. 11. listopada. U Zadru."},
    211: {634: "1 U originalu je ovo ime ponovljeno."},      # the footnote's mark is not in the layer
    447: {647: "1 Prema stilu inkarnacije."},
    276: {486: "1382. 3. veljače. U Rimu."},
}, 17: {
    413: {678: ""},        # a speck read as a footnote
}, 18: {
    # nos. 29-32 are headed »1935.« in print, a misprint for 1395 (so the Summarium and the sequence)
    55: {262: "1395. 10. lipnja. (U Zagrebu).", 415: "1395. 10. lipnja. (U Zagrebu).", 568: "1395. 10. lipnja. (U Zagrebu)."},
    56: {117: "1395. 10. lipnja. (U Zagrebu)."}, 177: {92: "115."},
    213: {579: ""}, 256: {42: ""}, 261: {56: ""}, 278: {661: ""}, 281: {51: ""},      # specks
}}
# Numbers the print passes over: XIV's last charter is headed »435.« right after 433 (its Summarium lists it as 434).
SKIPPED_NUMBERS = {14: {434}}
# From Vol. XIV on, pages are scanned higher and the first line of text often stands above 65 pt (some 220 pages):
# only the page number at the top is taken for the running head, not everything above that height.
HEAD_BY_SHAPE_FROM = 14
# From Vol. XIII on, the text layer gives most footnotes the body's size (9.9 pt), some 9.0: a footnote is also a line
# that starts with a footnote mark after a gap (body lines are 13.5 pt apart, the gap above a footnote 16-110 pt);
# it and everything below it on the page are footnotes. The size limit is 0.5 pt under the body there.
FOOTNOTE_MARKS_FROM = 13
# Vol. XV (1934) is set anew: the page number stands at the outer corner, down to 75 pt; line ends have a doubled hyphen
# that the text layer reads as »*«, »^«, »=«, »~« or »«« (some 2,800 lines); footnotes are upright and source notes italic,
# so a source note at a page foot is told by its type; the sheet mark is »Codex Diplomaticus XV. 4«.
# The layer cannot read this italic (»fiaptof« for »kaptol«) nor many digits: those lines are taken from Tesseract (hrv+eng),
# word boxes cached in sources/ocr/volNN/pNNNN.tsv. Round brackets are printed as angle brackets.
SET_OF_1934 = {15}
# From Vol. XVI (1976) the print is regular and the layer reads its italic: page number centred, summary and text 9.9 pt,
# source note and footnotes 9.0 pt, lines 13 pt apart, a gap of 18 pt or more between the parts. So the parts are told by
# size and gap; the italic, lost on some lines, only helps. Months have their Croatian names; the sheet mark is »14 CODEX«.
SET_OF_1976_FROM = 16
# Lines the print has in the wrong order, by the edition's own errata: PDF page -> heights of the two lines to exchange.
# XVII p. 213: the date line of no. 151 is printed above its number.
SWAPPED_LINES = {16: {82: (372, 385)}, 17: {213: (97, 116)}}
PART_GAP = 17
# XVII is scanned larger: text 10.9 pt (9.9 on nine pages), source notes and footnotes 9.0-10.0. There the limit of the
# small print is half a point under the page's own text; XVI keeps the fixed 9.5 pt.
OWN_SMALL_PRINT_FROM = 17
FOOTNOTE_MARK = re.compile(r"^[\d*'¹²³]{1,2}\s+\S")
MONTHS = {
    "januar": 1, "sije": 1, "februar": 2, "velja": 2, "mart": 3, "ožuj": 3,
    "april": 4, "trav": 4, "maj": 5, "svib": 5, "jun": 6, "lip": 6,
    "jul": 7, "srp": 7, "august": 8, "kolovoz": 8, "septemb": 9, "ruj": 9,
    "oktob": 10, "octob": 10, "jann": 1, "listopad": 10, "novemb": 11, "studen": 11,
    "decemb": 12, "prosin": 12,
}
HEADING = re.compile(
    r"^\W*1[23]\d\d\)?[,.] ?\(?\d{1,2}\. ?(?:januara|februara|marta|aprila|maja|juna|jula|"
    r"augusta|septembra|oktobra|novembra|decembra)")
LOOSE_HEADING = re.compile(r"^\W*1\S{3}[,.] ?\(?\d{1,2}[,.] ")


def visual_lines(page):
    """Join OCR fragments sharing a baseline into one printed line."""
    frags = []
    # TEXTFLAGS_TEXT leaves out the page scans, which would make this very slow.
    for block in page.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]:
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            if spans:
                frags.append((line["bbox"], spans))
    frags.sort(key=lambda f: (f[0][1], f[0][0]))
    rows = []
    for bbox, spans in frags:
        if rows and abs(rows[-1][0] - bbox[1]) < 4:
            rows[-1][1].append((bbox, spans))
        else:
            rows.append([bbox[1], [(bbox, spans)]])
    for y, parts in rows:
        parts.sort(key=lambda p: p[0][0])
        spans = [s for _, ss in parts for s in ss]
        chars = sum(len(s["text"]) for s in spans)
        yield {
            "text": " ".join("".join(s["text"] for s in ss).strip() for _, ss in parts),
            "top": min(b[1] for b, _ in parts), "bottom": max(b[3] for b, _ in parts),
            "x0": parts[0][0][0], "x1": parts[-1][0][2], "y": y,
            "size": max(s["size"] for s in spans),
            "italic": sum(len(s["text"]) for s in spans if "Italic" in s["font"]) > chars / 2,
            "bold": sum(len(s["text"]) for s in spans if "Bold" in s["font"]) > chars / 2,
        }


def read_lines(page_lines, readings, width):
    """Put the readings of READ_LINES in place of the garbled lines (or in the gap where the layer has none)."""
    for y, text in readings.items():
        number = re.fullmatch(r"\d{1,3}\.", text) is not None
        found = [l for l in page_lines if abs(l["y"] - y) < 4]
        for extra in found[1:] if text else found:
            page_lines.remove(extra)
        if not text:
            continue
        line = found[0] if found else {"y": y}
        if not found:
            page_lines.append(line)
        line.update(text=text, read=True, italic=False, bold=True, size=13 if number else 9.9)
        if number or "x0" not in line:
            line.update(x0=width / 2 - 13, x1=width / 2 + 13)
    page_lines.sort(key=lambda l: l["y"])


SHEET_MARK = re.compile(r"[CG]\s*O\s*D\s*\.\s*D\s*I\s*P\s*L|^\W*Codex\s+Dip\w+\W+[XVI]+", re.I)   # printer's sheet mark »COD. DIPL. XII. 26«


def is_sheet_mark(text):
    """»COD. DIPL. XII.«, the bare sheet number printed beside it, or a speck with no letter or digit."""
    return bool(SHEET_MARK.search(text) or re.fullmatch(r"\s*\d{1,2}\s*", text) or not re.search(r"\w", text))


def is_number_line(line, width, last=None):
    """`last`: the previous number read. In Vol. XII many numbers are printed (or OCR'd) at body size,
    so a smaller centred number is taken only when it is one of the next few in the sequence."""
    centre = (line["x0"] + line["x1"]) / 2
    if abs(centre - width / 2) >= width * 0.14:
        return False
    text = line["text"].strip()
    # Bold is lost on about half the pages, so rely on size, position and shape.
    if line["size"] > 11.5 and re.fullmatch(r"[•·. ]*(?=.*\d)[\dlIiOoSBß ]{1,5}\s?[.,]?", text):
        return True
    # XII prints some at 8.5 pt (»246.«), without the full stop (»3 4 6«) or as »189- •«
    digits = re.sub(r"\D", "", text)
    return (last is not None and line["size"] > 8.0 and bool(digits) and 0 < int(digits) - last <= 5
            and re.fullmatch(r"[\d ]+[.,\-]?\s*[•·]?", text) is not None)


DOUBLE_HYPHEN = re.compile(r"(?<=[^\W\d_])\s?[*=^~«\-\u00ad]+$")


def join(lines, double_hyphens=False):
    out = ""
    for text in (l["text"].strip() for l in lines):
        if double_hyphens and not ("»" in text and text.endswith("«")):
            text = DOUBLE_HYPHEN.sub("-", text)
        if out.endswith(("-", "­")):
            out = out[:-1].rstrip("­") + text
        else:
            out = f"{out} {text}" if out else text
    return out.replace("­", "").strip()


def parse_date(line):
    """'1301, 23. maja. U Napulju.' -> year, month, day, place of issue."""
    year = re.search(r"\b(1[0-4]\d\d)\b", line)
    result = {"year": int(year.group(1)) if year else None,
              "month": None, "day": None, "place_as_printed": None}
    place = re.search(r"[.,]\s*\(?((?:U|Na|Kod|Pod|Pred|Blizu)\s+[^.()]+?)\)?\s*\.?\s*$", line)
    if place:
        result["place_as_printed"] = place.group(1).strip()
    if year:
        rest = line[year.end():]
        # the first month named: a line may give a second date ("1345, 1. decembra. … — 1349, 16. februara")
        # days are printed "29 oktobra", "9, oktobra", "10- decembra" or "8.¹ jula" too (Vol. XI)
        hits = []
        for stem, number in MONTHS.items():
            hit = re.search(r"(?:(?<!\d )\b(\d{1,2})\s?[.,\-]?(?:[¹²³*]|(?<=\.)1(?= ))?\s*)?\b" + stem + r"\w*", rest, re.I)
            if hit:
                hits.append((hit.start(), number, int(hit.group(1)) if hit.group(1) else None))
        if hits:
            _, result["month"], result["day"] = min(hits)
    return result


def word_boxes(path, number):
    """Tesseract's words on a page as (x, y of the middle, text), in points; cached."""
    from ocr_check import ROOT as root, TESSDATA, TESSERACT
    cache = root / "sources" / "ocr" / path.name[4:9]
    target = cache / f"p{number:04d}.tsv"
    if not target.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with fitz.open(path) as pdf, tempfile.TemporaryDirectory() as work:
            image = Path(work) / "page.png"
            pdf[number - 1].get_pixmap(dpi=300, colorspace=fitz.csGRAY).save(image)
            done = subprocess.run([TESSERACT, str(image), "stdout", "--tessdata-dir", str(TESSDATA), "-l", "hrv+eng",
                                   "--psm", "4", "-c", "tessedit_create_tsv=1"], capture_output=True, check=True,
                                  env={**os.environ, "OMP_THREAD_LIMIT": "1"})
        target.write_bytes(done.stdout)
    boxes = []
    for row in target.read_text(encoding="utf-8").splitlines()[1:]:
        cells = row.split("\t")
        if len(cells) == 12 and cells[11].strip():
            left, top, _, high = (int(c) * 72 / 300 for c in cells[6:10])
            boxes.append((left, top + high / 2, cells[11].strip()))
    return boxes


def letters(text):
    return re.sub(r"[\W_]", "", text).casefold()


def take_second_reading(line, boxes):
    """Put Tesseract's reading of a line in place of the layer's, when it is recognisably the same line."""
    low, high = line["top"], line["bottom"]
    found = sorted(b for b in boxes if low + 1 < b[1] < high - 1 and line["x0"] - 12 < b[0] < line["x1"] + 6)
    text = " ".join(w for _, _, w in found)
    line["layer"] = line["text"]
    dated = line["italic"] or re.match(r"\W*(1[34]\d\d|[OО]k[oо])\b", text)
    if dated and difflib.SequenceMatcher(None, letters(line["text"]), letters(text), autojunk=False).ratio() >= 0.5:
        text = re.sub(r"(?<!\S)C(?=Sig|S[hl]|Na [hfB]|V\. |Vidi)", "(", text)              # the italic bracket
        text = re.sub(r"(?<!\S)[lTLf]z(?= [a-z]|vor)", "Iz", text)
        text = re.sub(r"\b(?:[BfAH]|fi)r[po]tu\b", "hrptu", text)
        if "(" in text and ")" not in text:
            text = re.sub(r"(?<=[\d.]) ?J(?=[\s.,]|$)", ")", text)
        text = re.sub(r"^\W*\s?S[hl][ijy]{1,2}[eé]?d[đ]?[ijt]\b", "(Slijedi", text)
        line["text"] = re.sub(r"^[^\w(»„]+(?=\w)", "", text)      # a speck before the line
    else:
        line["unmatched"] = text


def restore_print(text):
    """Signs of the 1934 typeface the layer has no letter for: »⟨!⟩« is the editor's (!), »,-« the semicolon."""
    text = re.sub(r"[<({^] ?[!Iil1] ?[>)}]", "(!)", text)
    text = re.sub(r",[-•■]+(?=\s|$)|(?<=[a-z])/(?=\s|$)|\s,[-•](?=\s|$)", ";", text)
    text = re.sub(r"(?<!\S)[\^€{](?=\w)", "(", text.replace("<", "(").replace(">", ")"))
    text = re.sub(r"(?<!\S)[•\\~■]+(?=\w)|(?<=\w)[•\\~■]+(?!\S)|(?<!\S)[•\\~■^/]+(?!\S)", "", text)       # specks
    # numerals of the years with their raised endings: »C C Cm o« = CCCmo, »CCC0« = CCC°
    text = re.sub(r"\b[MCLX](?: [CLX]){1,3}(?![a-z]{2})", lambda m: m.group().replace(" ", ""), text)
    text = re.sub(r"\b([MDCLXVI]{1,9})(?:\.?mo|(?:m|ffl|rn) ?[0o6°])(?=[\s.,;:)CL]|$)", r"\1mo", text)
    text = re.sub(r"\b([MDCLXVI]{2,9})\.?[0°](?=[\s.,;]|$)", r"\1°", text)
    return re.sub(r"\s{2,}", " ", text).strip()


NUMERAL = re.compile(r"M?(?:CM|CD|D?C{0,4})(?:XC|XL|L?X{0,4})(?:IX|IV|V?I{0,4})")
SPLIT_F = re.compile(r"(?<!\S)((?:circum|in|pre|con|inter|bene|signi|re|ref|contra|gul|Mata|Vy|prol)?f) (?=[a-z]{2})")


def restore_1976(text):
    """From XVI: numerals with raised endings (»CGCm0 LXXXm o« = CCCmo LXXXmo, »GCC0« = CCC°) and »f« set apart from its word."""
    def numeral(ending):
        def repair(m):
            plain = m.group(1).replace("G", "C").replace("O", "C")
            return plain + ending if NUMERAL.fullmatch(plain) else m.group()
        return repair
    after = r"(?=[\s.,;:)\]]|$)"
    text = re.sub(r"(?<=m)(?: ?)o(?=[LX]{2})", "o ", text)
    text = re.sub(r"(?<![\w°])([MCGOLXVI]{1,10})(?:(?:m|ra|rn|ro) ?[o0O°]{1,2}|™[0o]?|\"1?0)" + after, numeral("mo"), text)
    text = re.sub(r"(?<![\w°])([MCGOLXVI]{2,10})[0°]" + after, numeral("°"), text)
    text = re.sub(r"(?<![\w°])([MCGOLXVI]{3,10}(?<=[CGOLXVI]{3}))" + after, numeral(""), text)
    return SPLIT_F.sub(r"\1", text)


def clean_date_line(text):
    """»1374, 31. oktobra. «U Zadru).« -> »1374. 31. oktobra. (U Zadru).«: one form for the readings of one print."""
    text = re.sub(r"^\W+|[^\w).]+$", "", text)
    text = re.sub(r"^(1[34]\d\d),", r"\1.", text)
    text = re.sub(r"(?<=\d)[,:;](?= [a-z])", ".", text)
    text = re.sub(r"[«4](?=U )|[«‹](?=\w)", "(", text)
    text = re.sub(r"(?<=[\s(])(?:LI|ll|li|ii|II|11|u)(?= [A-ZČŠŽ])", "U", text)
    text = re.sub(r"\bdn (?=[A-Za-z])|\W(?:ćIn|in) (?=[A-Z])", lambda m: " (In " if m.group()[0] != "d" else "(In ", text)
    text = text.replace("  (", " (").replace("W yss", "Wyss")
    text = re.sub(r"\bKriz(?=ev)", "Križ", text)
    text = re.sub(r"\bCazm", "Čazm", re.sub(r"\bVi[Sš]egra(?:d|đ|dđ)u", "Višegradu", text))
    if ")" in text and "(" not in text:
        text = re.sub(r"\bU (?=[A-ZČŠŽ])", "(U ", text, count=1)
    return text


def corner_head(page_lines, width):
    """From XV: the page number at the outer corner and the specks above or beside it."""
    for k, line in enumerate(page_lines[:3]):
        text = line["text"].strip()
        if line["y"] >= 80 or len(text) > 8:
            return page_lines[:k] if all(len(l["text"].strip()) < 3 for l in page_lines[:k]) else []
        centre = (line["x0"] + line["x1"]) / 2
        if abs(centre - width / 2) > width * 0.2 and re.search(r"\w", text):
            return page_lines[:k + 1]
    return []


def mark_small_print(page_lines, own_limit):
    body = sorted(l["size"] for l in page_lines if len(l["text"]) > 40 and "x1" in l)
    limit = body[int(len(body) * 0.6)] - 0.5 if own_limit and body else 9.5
    for line in page_lines:
        line["small"] = line["size"] < limit and not line.get("read")


def parts_of_1976(page_lines, height, note_start=None):
    """From XVI: (page number lines, text lines, footnotes) of a page."""
    lines = [l for l in page_lines if l.get("read") or re.search(r"\w", l["text"])
             and not re.fullmatch(r"\W*[\d ]{1,3}\s*COD\W?[EF]\W?X\W*", l["text"].strip())]
    head = lines[:1] if lines and lines[0]["y"] < 92 and len(lines[0]["text"]) <= 12 else []
    for k in range(len(head) + 1, len(lines)):
        line, gap = lines[k], lines[k]["y"] - lines[k - 1]["y"]
        text = line["text"].strip()
        if line["y"] > height * 0.78 and gap >= (12.5 if line["small"] else 15) and (
                re.match(r"[\d*'¹²³]{1,2}[.)]?\s+\S", text) or line["small"] and gap >= 15 and not line["italic"]
                and not NOTE_START.match(text) and not (note_start and note_start.match(re.sub(r"\s", "", text).translate(LOOK_ALIKE)))):
            return head, lines[len(head):k], lines[k:]
    return head, lines[len(head):], []


def share_footnotes(notes, docs, page):
    """Give each footnote of a page to the charter on that page that carries its mark; one whose mark is not
    found goes with the footnote before it (or after it), else to the page's last charter."""
    owners = []
    for line in notes:
        mark = re.match(r"\d", line["text"].strip())
        found = None
        for doc in docs[-6:] if mark else ():
            here = " ".join(l["text"] for l in doc["lines"] if l["page"] == page and not l["small"])
            if re.search(r"(?:[^\W\d_]|[)»«])[.,;:)»«]{0,2}(?: ?[.,;])?" + mark.group() + r"(?![\w.])", here):
                found = doc
                break
        for doc in docs[-6:] if mark and not found else ():     # »(XVII st.)1«: the mark stands in the source note (XVIII/128)
            if any(l["page"] == page and l["small"] and re.search(r"st\.\)" + mark.group() + r"(?![\w.])", l["text"]) for l in doc["lines"]):
                found = doc
        owners.append(found or (owners[-1] if owners else None))
    first = next((o for o in owners if o), docs[-1] if docs else None)
    for line, owner in zip(notes, owners):
        if owner or first:
            (owner or first)["footnotes"].append(line)


def running_head(page_lines, width):
    """The page number at the top (»— 151 —«, OCR also »— I l l -«) and specks beside it: the lines to leave out."""
    if not page_lines:
        return []
    first = next((l for l in page_lines[:2] if re.search(r"\d", l["text"])), page_lines[0])   # a speck may stand above it
    centred = abs((first["x0"] + first["x1"]) / 2 - width / 2) < width * 0.14
    if first["y"] >= 65 or not centred or len(re.findall(r"[^\W\d_]", first["text"])) >= 6:
        return []
    return [l for l in page_lines if l["y"] - first["y"] < 10 and len(l["text"]) < 20]


def read_documents(pdf, swapped=None, blank=(), small_numbers=False, lost=None, footnote_marks=False,
                   readings=None, head_by_shape=False, set_of_1934=False, boxes=None, set_of_1976=False, swapped_lines=None, own_small_print=False, relative=False):
    """`swapped` maps PDF pages bound out of order to the page that should be read in their place;
    `blank` pages are skipped."""
    docs, current, offsets = [], None, Counter()
    last = 0 if own_small_print else None  # the last document number read
    swapped = swapped or {}
    for index in (swapped.get(n, n) - 1 for n in range(1, len(pdf) + 1) if n not in blank):
        page = pdf[index]
        width, height = page.rect.width, page.rect.height
        if lost and index + 1 in lost:
            number, date_line = lost[index + 1]
            last = int(re.sub(r"\D", "", number))
            current = {"ocr_number": number, "pdf_page": index + 1, "footnotes": [],
                       "lines": [{"text": date_line, "x0": 0, "x1": 0, "y": 0, "size": 10, "italic": False,
                                  "bold": True, "page": index + 1}]}
            docs.append(current)
        page_lines = list(visual_lines(page))
        if readings and index + 1 in readings:
            read_lines(page_lines, readings[index + 1], width)
        if set_of_1976:
            for y in (swapped_lines or {}).get(index + 1, ())[:1]:
                k = next(k for k, l in enumerate(page_lines) if abs(l["y"] - y) < 4)
                a, b = page_lines[k:k + 2]
                a["y"], b["y"] = b["y"], a["y"]
                page_lines[k:k + 2] = [b, a]
            mark_small_print(page_lines, own_small_print)
            head, body_lines, notes = parts_of_1976(page_lines, height, NOTE_START_1981 if own_small_print else None)
            for line in head:
                digits = re.sub(r"\D", "", line["text"])
                if digits:
                    offsets[index + 1 - int(digits)] += 1
            for line in body_lines + notes:
                line["page"], text = index + 1, line["text"].strip()
                if text.replace(" ", "").startswith("SUMMARIUM"):
                    return docs, offsets
                if line not in notes and is_number_line(line, width, last):
                    last = int(re.sub(r"\D", "", text))
                    current = {"ocr_number": text, "pdf_page": index + 1, "lines": [], "footnotes": []}
                    docs.append(current)
                elif current and line not in notes:
                    current["lines"].append(line)
            share_footnotes(notes, docs, index + 1)
            continue
        head = running_head(page_lines, width) if head_by_shape else []
        if set_of_1934:
            head = corner_head(page_lines, width)
            page_lines = [l for l in page_lines if l in head or l.get("read") or re.search(r"\w", l["text"])]   # specks
            while page_lines and page_lines[-1]["y"] > height * 0.8 and (
                    SHEET_MARK.search(page_lines[-1]["text"]) or not re.search(r"\w\w", page_lines[-1]["text"])):
                page_lines.pop()       # sheet mark, or a speck under the text
        # From XII: a footnote is at least 1 pt smaller than the page's body text (scans differ in scale:
        # body text runs 9.0-9.8 pt, footnotes about 7.5); VIII-XI keep the fixed 9.5 pt limit.
        body = sorted(l["size"] for l in page_lines if len(l["text"]) > 40)
        small_limit = min(body[len(body) // 2] - 1.0, 9.5) if small_numbers and body else 9.5
        if footnote_marks and body:
            small_limit = body[len(body) // 2] - 0.5
        # OCR sizes are noisy (XII p. 15: body lines from 8.7 to 11 pt), so from XII a footnote is only a small
        # line in the run of small lines that ends the page: an italic remark mid-page is not taken for one.
        tail_from = len(page_lines)
        if small_numbers:
            while tail_from and not (set_of_1934 and page_lines[tail_from - 1]["italic"]) and (
                    page_lines[tail_from - 1]["size"] < small_limit
                                 or is_sheet_mark(page_lines[tail_from - 1]["text"])):
                tail_from -= 1
        while (set_of_1934 or relative) and 0 < tail_from < len(page_lines) and not (       # a body line in small OCR size (XV/205)
                page_lines[tail_from]["y"] - page_lines[tail_from - 1]["y"] >= 16
                or re.match(r"\W*[\d*'!г]{1,2}\)?\s+\S", page_lines[tail_from]["text"])):
            tail_from += 1
        marked_from = len(page_lines)
        if footnote_marks:
            # below the page's last charter number only (XIV/140: a speck »'« before »Original«; XIV/193: »1 9 3 .«)
            numbered = [k for k, l in enumerate(page_lines) if k and is_number_line(l, width, last)]
            for k in range(numbered[-1] + 1 if numbered else 1, len(page_lines)):
                line = page_lines[k]
                if (line["y"] > height * 0.5 and line["y"] - page_lines[k - 1]["y"] >= 16
                        and FOOTNOTE_MARK.match(line["text"].strip())):
                    marked_from = k
                    break
            tail_from = min(tail_from, marked_from)
        if boxes:
            for position, line in enumerate(page_lines):
                if not line.get("read") and position < marked_from and len(re.sub(r"[\W\d_]", "", line["text"])) > 3 and (
                        line["italic"] or re.match(r"\W*1[34]\S\S\S?\s|\W*[OО]k[oо] 1", line["text"]) and position
                        and is_number_line(page_lines[position - 1], width, last)):
                    take_second_reading(line, boxes[index + 1])
                line["text"] = restore_print(line["text"])
        for position, line in enumerate(page_lines):
            text = line["text"].strip()
            line["page"] = index + 1
            # SUMMARIUM (OCR varies: »SUAAARIU/n.« in XII, at 15.7 pt there)
            if line["size"] > 15 and re.match(r"(?i)su[\w/^]{4,}", text):
                return docs, offsets
            top = any(line is l for l in head) if head_by_shape else line["y"] < 65
            if not line.get("read") and top or (line["y"] < 90 and re.fullmatch(r"[—-]\s*\S{1,4}\s*[—-]", text)):
                digits = re.sub(r"\D", "", text)  # running head
                if digits:
                    offsets[index + 1 - int(digits)] += 1
                continue
            if is_number_line(line, width, last if small_numbers else None):
                digits = re.sub(r"\D", "", text)
                if digits and (last is None or 0 < int(digits) - last <= 20):
                    last = int(digits)
                current = {"ocr_number": text, "pdf_page": index + 1, "lines": [], "footnotes": []}
                docs.append(current)
                continue
            if current is None:
                continue
            if re.match(r"^(INDEX|KAZALO)\b", text) and line["size"] > 11.5:
                return docs, offsets
            if re.match(r"^DODATAK\b", text) and line["size"] > 11.5:
                continue  # heading of the additions (XI 485-487): their numbers go on in sequence
            if small_numbers and position >= tail_from and line["y"] > height * 0.6 and (
                    is_sheet_mark(text) or relative and re.match(r"\W*[CG]OD\.", text)):
                if not relative:
                    current["footnotes"].append(line)       # the sheet mark at the page foot, whatever its size
            elif position >= marked_from:
                current["footnotes"].append(line)
            elif line["size"] < small_limit and line["y"] > height * 0.6 and (not small_numbers or position >= tail_from):
                current["footnotes"].append(line)
            else:
                current["lines"].append(line)
    return docs, offsets


def split_at_lost_numbers(docs, footnotes_follow=False):
    """Where the printed sequence skips a few numbers, their figures were garbled
    by OCR: split the preceding document at the date headings found inside it."""
    values = [int(re.sub(r"\D", "", d["ocr_number"]) or 0) for d in docs]
    out = []
    for i, doc in enumerate(docs):
        out.append(doc)
        if i + 1 >= len(docs) or not 2 <= values[i + 1] - values[i] <= 4:
            continue
        lines, cuts = doc["lines"], []
        for k in range(1, len(lines)):
            if len(cuts) < values[i + 1] - values[i] - 1 and len(lines[k]["text"]) < 80                     and HEADING.search(lines[k]["text"]):
                number = values[i] + len(cuts) + 1
                cut = k - 1 if not re.search(r"[^\W\d_]{3}", lines[k - 1]["text"])                     or str(number) in lines[k - 1]["text"] else k
                cuts.append((cut, k))
        if not cuts:  # date line garbled too (X/295: "1§38, 27, j-úUj«."): loose shape + italic summary next
            for k in range(1, len(lines) - 1):
                if (len(cuts) < values[i + 1] - values[i] - 1 and len(lines[k]["text"]) < 60
                        and not lines[k]["italic"] and lines[k + 1]["italic"]
                        and LOOSE_HEADING.search(lines[k]["text"])):
                    cuts.append((k, k))
        if cuts:
            doc["lines"] = lines[:cuts[0][0]]
            ends = [c for c, _ in cuts[1:]] + [len(lines)]
            parts = [{"ocr_number": "", "pdf_page": lines[k]["page"], "lines": lines[k:end], "footnotes": []}
                     for (_, k), end in zip(cuts, ends)]
            if footnotes_follow:    # from XII: a page's footnotes go with the part printed on that page
                notes, doc["footnotes"] = doc["footnotes"], []
                for note in notes:
                    owner = doc
                    for part in parts:
                        start = part["lines"][0] if part["lines"] else None
                        if start and (start["page"], start["y"]) < (note["page"], note["y"]):
                            owner = part
                    owner["footnotes"].append(note)
            out.extend(parts)
    return out


# From XV: the line that opens a source note. The note may quote an endorsement in upright type after it.
NOTE_START = re.compile(r"^\W*(?:I[zs]vorni|Dva [io]|Orig|Ovjer|Prijepis|Prepis|Suvremen|Savremen|Iz (?!godine)|Nala[zs]i se|Na (?:[hf]rptu|listini|le[đd])|Pečat"
                        r"|Notar|Papir|Kopija|Regest)")


# XVII: many source notes have the text's size in the layer, so they are also told by their first words (read without spaces,
# as names are letterspaced: »L u c i o«) or by their lines standing 9-12 pt apart instead of 13.
NOTE_START_1981 = re.compile(
    r"^\W*(?:[it](?=Orig))?(?:Or\.?(?:ig|na)|Dva(?:or|iz)|I[zs]vorni|T[irn]{1,2}an?[a-z]{0,2}m|T[rn]an?s|Rukopis:|Ovdjejedonesen|Bibliothe|Ripp|Prema|Poprij|Prijep|Prepis|Ovj[ei]r|Suvremen|Kopija|Regest|Regist|Iz(?:rukop|ovj|origin|prijep|ispr|potvr|ostav|registr)|"
    r"(?:[GIJ]\.)*Luci[ou]|Laszow|F[ea][j3]er|I?[FT]arlat|Tkal[čcб]|Rui[ćc]|Maku[šs]|Ljubi|[ŠS]ibenski?[dđ]|Ra[čc]ki|Wenze|Thall|Gelci|Starin|Glasnik|Vjesnik|Cod\.(?:dipl|com)|Codex|Kukulj|Ker[cč]s|Katona|Theiner|Smi[čc]ik|"
    r"Cicc?ar|Bullar|Eubel|Krasi[ćc]|Radoni|[ŠS]i[šs]i[ćc]|Ripoll|Truhel|Teleki|Zichy|Kadlec|Monumenta|Mon\.|Ispod(?:pe[čc]|tek)|Nad?tekst|Na(?:dnu|hrptu|ispravi|pole[đd]|le[đd]|kraju|listini|pli[ck]i)|Nota:|"
    r"Diversa|Sveu[čc]|Arhiv|Histori|Nala[zs]ise|Pe[čc]at|Dokument|Isprava)")
LOOK_ALIKE = str.maketrans("аеосрхкмтАЕОСРХКМТВНіјЅé1óг", "aeocpxkmtAEOCPXKMTBHijSelor")


def note_of_1981(lines, first):
    """Index of the line that opens the source note, or None."""
    def gap(k):
        return lines[k]["y"] - lines[k - 1]["y"] if k < len(lines) and lines[k]["page"] == lines[k - 1]["page"] else None
    for k in range(max(first, len(lines) - 45), len(lines)):
        above = gap(k)
        if above is not None and above < 13.7:
            continue
        rest = [g for g in map(gap, range(k + 1, len(lines))) if g is not None]
        plain = re.sub(r"\s", "", lines[k]["text"]).translate(LOOK_ALIKE)
        if NOTE_START_1981.match(plain) or above and rest and rest[0] < 10.6 and max(rest) < 12.7:
            return k
    return None


ENDORSED = re.compile(r"^\W*(?:C?(?:[NM]a|Izvana na) (?:[hfB]|fi)r[po]tu\b|I[zs]vana ?:)")       # »Na hrptu: Pro Martino …«, mostly upright
# A remark that ends the charter text but was joined to the note: »(Signum not.)«, »(Slijedi …)«
TEXT_TAIL = re.compile(r"((?:[a-z]+[.,]? ){0,3}\(?[Ss]ig\w*\.? ?not\w*[.,]?\)?\.?|\((?:Slijedi|Sledi|Vidi)[^)]*\)\.?)\s+(?=\S)")


def bounds_of_1976(lines, start):
    """From XVI: where the summary ends and the source note begins, by gap and size."""
    def parted(k):
        return lines[k]["page"] == lines[k - 1]["page"] and lines[k]["y"] - lines[k - 1]["y"] >= PART_GAP
    end_regest = start
    while end_regest < len(lines) and not lines[end_regest]["small"] and (
            end_regest == start or not parted(end_regest)) and (
            lines[end_regest]["italic"] or end_regest > start and lines[end_regest]["page"] == lines[end_regest - 1]["page"]):
        end_regest += 1
    end_text = len(lines)
    while end_text > end_regest and (lines[end_text - 1]["small"] or lines[end_text - 1]["italic"]):
        end_text -= 1
    for k in range(max(end_regest, end_text - 6), end_text):
        if NOTE_START.match(lines[k]["text"]) and (k == end_regest or parted(k) or lines[k]["page"] != lines[k - 1]["page"]):
            return end_regest, k
    return end_regest, end_text


def structure(doc, number, volume, offset):
    before, early = EARLY_OFFSET.get(volume, (0, offset))
    offset = early if doc["pdf_page"] < before else offset
    doubled = volume in SET_OF_1934
    lines = doc["lines"]
    flags = []
    if re.sub(r"\D", "", doc["ocr_number"]) != str(number):
        flags.append("number_ocr_mismatch")
    start = 0
    date_text = ""
    while doubled and len(lines) > 1 and len(lines[0]["text"].strip()) < 4:
        lines = lines[1:]       # a speck between the number and the date line
    if lines and (not lines[0]["italic"] or doubled and re.match(r"\W*1[34]\d\d\W", lines[0]["text"])) and re.search(r"1[0-4]\d\d|^Bez|^138 ?\.|^12\(9\d\)", lines[0]["text"]):
        date_text, start = lines[0]["text"].strip(), 1
    else:
        flags.append("no_date_line")
    if doubled and len(lines) > start + 1 and len(lines[start]["text"].strip()) < 3 and lines[start + 1]["italic"]:
        start += 1              # a speck before the summary
    end_regest = start
    while end_regest < len(lines) and lines[end_regest]["italic"]:
        end_regest += 1
    end_text = len(lines)
    while end_text > end_regest and lines[end_text - 1]["italic"]:
        end_text -= 1
    if volume in RELATIVE_SMALL_PRINT and end_text < len(lines) and len(lines[end_text]["text"].strip()) <= 24 and re.search(
            r"n\W?o\W?[tf]", lines[end_text]["text"]):
        end_text += 1
    if volume >= SET_OF_1976_FROM:
        end_regest, end_text = bounds_of_1976(lines, start)
    if volume >= OWN_SMALL_PRINT_FROM:
        found = note_of_1981(lines, end_regest)
        end_text = found if found is not None and (found < end_text or not lines[found]["italic"]) else end_text
    if doubled:
        for k in range(max(end_regest, len(lines) - 25), end_text):
            if lines[k]["italic"] and NOTE_START.match(lines[k]["text"]) or ENDORSED.match(lines[k]["text"]):
                end_text = k
                break
    footnotes = doc["footnotes"]
    if volume >= OWN_SMALL_PRINT_FROM:      # footnotes under a source note in the middle of a page
        for k in range(end_text + 1, len(lines)):
            if re.match(r"\W*[1¹*]\)?\s+\S", lines[k]["text"]) and lines[k]["y"] - lines[k - 1]["y"] >= 9 and not re.search(
                    r"(?:br|nr|p|str|sv|kaps|fasc|vol|od|do|[IVX])\.?,?$", lines[k - 1]["text"].strip()):
                lines, footnotes = lines[:k], lines[k:] + footnotes
                break
    regest = join(lines[start:end_regest], doubled)
    body = join(lines[end_regest:end_text], doubled)
    note = join(lines[end_text:], doubled)
    if (doubled or volume >= SET_OF_1976_FROM) and TEXT_TAIL.match(note):
        tail = TEXT_TAIL.match(note)
        body, note = join([{"text": body}, {"text": tail.group(1)}]), note[tail.end():]
    if doubled and not regest and re.match(r"B ?i ?l ?j ?e ?š ?k ?a ?\.", body):      # the edition's word for a notice
        regest, body = "Bilješka.", re.sub(r"^B ?i ?l ?j ?e ?š ?k ?a ?\.\s*", "", body)
    if volume >= SET_OF_1976_FROM:
        body = restore_1976(body)
    if not regest:
        flags.append("no_regest")
    if not body:
        flags.append("no_text")
    if not note:
        flags.append("no_source_note")
    if doubled:
        date_text = clean_date_line(date_text)
    if volume >= SET_OF_1976_FROM:
        date_text = re.sub(r"(?<=\. )(\d) (\d) ?\.", r"\1\2.", re.sub(r"\s+", " ", date_text))     # »2 3 . svibnja«
        date_text = re.sub(r"^(1[34]\d\d) (?=\d)", r"\1. ", date_text)
        date_text = re.sub(r"(?<=[a-z])[.,]? ?(?=\(?U [A-ZČŠŽ])", ". ", date_text)
    date = parse_date(date_text)
    if date["year"] is None:
        flags.append("no_year")
    return {"id": f"cdc-{volume:02d}-{number:04d}", "volume": volume, "number": number,
            "pdf_page": doc["pdf_page"],
            "printed_page": SWAPPED_PAGES.get(volume, {}).get(doc["pdf_page"], doc["pdf_page"]) - offset,
            "date_text": date_text, **date, "regest_hr": regest, "text": body,
            "source_note": note, "footnotes": join(footnotes, doubled), "flags": flags}


def lost_records(volume, records):
    """Records for the charters on pages missing from the scan (LOST_PAGES), put in their place in the sequence."""
    for pdf_page, entries in LOST_PAGES.get(volume, {}).items():
        for number, printed, date_text, entry in entries:
            records.append({"id": f"cdc-{volume:02d}-{number:04d}", "volume": volume, "number": number, "pdf_page": pdf_page,
                            "printed_page": printed, "date_text": date_text, **parse_date(date_text),
                            "regest_hr": f"[Summarium:] {entry}", "text": "", "source_note": "", "footnotes": "",
                            "flags": ["page_missing"]})
        before = max((r for r in records if r["number"] < entries[0][0]), key=lambda r: r["number"])
        before["flags"].append("page_missing")      # its end stands on the missing pages
    return sorted(records, key=lambda r: r["number"])


def number_documents(docs, skipped=()):
    """Follow the printed sequence; OCR digits only resynchronise after a gap."""
    expected = 1
    for i, doc in enumerate(docs):
        while expected in skipped:
            expected += 1
        read = re.sub(r"\D", "", doc["ocr_number"])
        if read and int(read) != expected:
            following = [re.sub(r"\D", "", d["ocr_number"]) for d in docs[i + 1:i + 3]]
            if following == [str(int(read) + 1), str(int(read) + 2)]:
                expected = int(read)
        yield expected, doc
        expected += 1


def main():
    volume, path = int(sys.argv[1]), Path(sys.argv[2])
    small_numbers = volume >= SMALL_NUMBERS_FROM or volume in RELATIVE_SMALL_PRINT
    footnote_marks = volume >= FOOTNOTE_MARKS_FROM or volume in RELATIVE_SMALL_PRINT
    with fitz.open(path) as pdf:
        boxes = None
        if volume in SET_OF_1934:
            numbers = range(1, len(pdf) + 1)
            with ThreadPoolExecutor(os.cpu_count()) as pool:
                boxes = dict(zip(numbers, pool.map(lambda n: word_boxes(path, n), numbers)))
        docs, offsets = read_documents(pdf, SWAPPED_PAGES.get(volume), BLANK_PAGES.get(volume, ()),
                                       small_numbers, LOST_HEADINGS.get(volume),
                                       footnote_marks, READ_LINES.get(volume),
                                       volume >= HEAD_BY_SHAPE_FROM, volume in SET_OF_1934, boxes,
                                       volume >= SET_OF_1976_FROM, SWAPPED_LINES.get(volume),
                                       volume >= OWN_SMALL_PRINT_FROM, volume in RELATIVE_SMALL_PRINT)
    offset = offsets.most_common(1)[0][0]  # PDF page minus printed page
    records = [structure(d, n, volume, offset)
               for n, d in number_documents(split_at_lost_numbers(docs, small_numbers),
                                       SKIPPED_NUMBERS.get(volume, ()))]
    records = lost_records(volume, records)
    out = ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    flags = {}
    for record in records:
        for flag in record["flags"]:
            flags[flag] = flags.get(flag, 0) + 1
    print(f"{len(records)} documents, last number {records[-1]['number']} -> {out}")
    print("flags:", flags)


if __name__ == "__main__":
    main()
