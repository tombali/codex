"""Split one CDC volume (PDF with text layer) into documents.

Uses the printed typography: bold number, larger date line, italic Croatian
summary, roman text, italic source note, small footnotes.

Usage: python pipeline/01_split.py 8 sources/primary/cdc_vol08_1301-1320.pdf
Writes data/documents/cdc_vol08.jsonl (text exactly as in the PDF's OCR layer).
Needs PyMuPDF.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
# PDF pages scanned out of printed order, per volume: each maps to the page read in its place.
# Vol. X: printed p. 157 is PDF p. 169 and p. 158 is PDF p. 168 (found by the cut in X/102).
SWAPPED_PAGES = {10: {168: 169, 169: 168}}
# Blank on the scan, but the text layer repeats another page (XI p. 645: the end of no. 417).
BLANK_PAGES = {11: {645}}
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
            "x0": parts[0][0][0], "x1": parts[-1][0][2], "y": y,
            "size": max(s["size"] for s in spans),
            "italic": sum(len(s["text"]) for s in spans if "Italic" in s["font"]) > chars / 2,
            "bold": sum(len(s["text"]) for s in spans if "Bold" in s["font"]) > chars / 2,
        }


def is_number_line(line, width):
    centre = (line["x0"] + line["x1"]) / 2
    # Bold is lost on about half the pages, so rely on size, position and shape.
    return (bool(re.fullmatch(r"[•·. ]*(?=.*\d)[\dlIiOoSBß ]{1,5}\s?[.,]?", line["text"].strip()))
            and line["size"] > 11.5 and abs(centre - width / 2) < width * 0.14)


def join(lines):
    out = ""
    for text in (l["text"].strip() for l in lines):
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


def read_documents(pdf, swapped=None, blank=()):
    """`swapped` maps PDF pages bound out of order to the page that should be read in their place;
    `blank` pages are skipped."""
    docs, current, offsets = [], None, Counter()
    swapped = swapped or {}
    for index in (swapped.get(n, n) - 1 for n in range(1, len(pdf) + 1) if n not in blank):
        page = pdf[index]
        width, height = page.rect.width, page.rect.height
        for line in visual_lines(page):
            text = line["text"].strip()
            line["page"] = index + 1
            if line["size"] > 18 and re.match(r"(?i)su[\w/]{4,}", text):  # SUMMARIUM (OCR varies)
                return docs, offsets
            if line["y"] < 65 or (line["y"] < 90 and re.fullmatch(r"[—-]\s*\S{1,4}\s*[—-]", text)):
                digits = re.sub(r"\D", "", text)  # running head
                if digits:
                    offsets[index + 1 - int(digits)] += 1
                continue
            if is_number_line(line, width):
                current = {"ocr_number": text, "pdf_page": index + 1, "lines": [], "footnotes": []}
                docs.append(current)
                continue
            if current is None:
                continue
            if re.match(r"^(INDEX|KAZALO)\b", text) and line["size"] > 11.5:
                return docs, offsets
            if re.match(r"^DODATAK\b", text) and line["size"] > 11.5:
                continue  # heading of the additions (XI 485-487): their numbers go on in sequence
            if line["size"] < 9.5 and line["y"] > height * 0.6:
                current["footnotes"].append(line)
            else:
                current["lines"].append(line)
    return docs, offsets


def split_at_lost_numbers(docs):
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
            out.extend({"ocr_number": "", "pdf_page": lines[k]["page"], "lines": lines[k:end], "footnotes": []}
                       for (_, k), end in zip(cuts, ends))
    return out


def structure(doc, number, volume, offset):
    lines = doc["lines"]
    flags = []
    if re.sub(r"\D", "", doc["ocr_number"]) != str(number):
        flags.append("number_ocr_mismatch")
    start = 0
    date_text = ""
    if lines and not lines[0]["italic"] and re.search(r"1[0-4]\d\d|^Bez", lines[0]["text"]):
        date_text, start = lines[0]["text"].strip(), 1
    else:
        flags.append("no_date_line")
    end_regest = start
    while end_regest < len(lines) and lines[end_regest]["italic"]:
        end_regest += 1
    end_text = len(lines)
    while end_text > end_regest and lines[end_text - 1]["italic"]:
        end_text -= 1
    regest = join(lines[start:end_regest])
    body = join(lines[end_regest:end_text])
    note = join(lines[end_text:])
    if not regest:
        flags.append("no_regest")
    if not body:
        flags.append("no_text")
    if not note:
        flags.append("no_source_note")
    date = parse_date(date_text)
    if date["year"] is None:
        flags.append("no_year")
    return {"id": f"cdc-{volume:02d}-{number:04d}", "volume": volume, "number": number,
            "pdf_page": doc["pdf_page"],
            "printed_page": SWAPPED_PAGES.get(volume, {}).get(doc["pdf_page"], doc["pdf_page"]) - offset,
            "date_text": date_text, **date, "regest_hr": regest, "text": body,
            "source_note": note, "footnotes": join(doc["footnotes"]), "flags": flags}


def number_documents(docs):
    """Follow the printed sequence; OCR digits only resynchronise after a gap."""
    expected = 1
    for i, doc in enumerate(docs):
        read = re.sub(r"\D", "", doc["ocr_number"])
        if read and int(read) != expected:
            following = [re.sub(r"\D", "", d["ocr_number"]) for d in docs[i + 1:i + 3]]
            if following == [str(int(read) + 1), str(int(read) + 2)]:
                expected = int(read)
        yield expected, doc
        expected += 1


def main():
    volume, path = int(sys.argv[1]), Path(sys.argv[2])
    with fitz.open(path) as pdf:
        docs, offsets = read_documents(pdf, SWAPPED_PAGES.get(volume), BLANK_PAGES.get(volume, ()))
    offset = offsets.most_common(1)[0][0]  # PDF page minus printed page
    records = [structure(d, n, volume, offset)
               for n, d in number_documents(split_at_lost_numbers(docs))]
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
