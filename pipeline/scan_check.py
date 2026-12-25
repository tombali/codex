"""Cut out doubtful words from the scan, so they can be read against the OCR text.

Usage:
  python pipeline/scan_check.py sheets 8 sources/primary/cdc_vol08_1301-1320.pdf FIELD OUTDIR [--all-high]
  python pipeline/scan_check.py record 8 ANSWERS.txt OUTDIR

`sheets` writes numbered contact sheets (PNG) with an index (index_FIELD.json). Each cell shows
the number, the line of the scan with the word underlined in red, and the word as it now reads.

`record` reads an answers file. One block per sheet, headed "@FIELD SHEET"; under it, only the
cells that are not simply right as they stand:
  12 Romam        the scan reads this
  15 ?            cannot be read: stays flagged
  18 -            not a word of the charter on its own (it was joined to the word before)
Every other cell of that sheet counts as read and correct. Results go to
data/manual/ocr_corrections_volNN.csv with rule "checked_on_scan".
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

import pymupdf

from ocr_check import FIELDS_FROM_TESSERACT

ROOT = Path(__file__).resolve().parent.parent
COLS, ROWS, CELL_W, CELL_H = 3, 22, 520, 48
FONT = "C:/Windows/Fonts/arial.ttf"


LOOKALIKE = str.maketrans("АВЕКМНОРСТХІаеорсухіј", "ABEKMHOPCTXIaeopcyxij")


def key(word):
    return re.sub(r"^[\W_]+|[\W_]+$", "", word.replace("(!)", "")).lower()


def broken(word):
    word = re.sub(r"[¹²³⁴⁵⁶⁷⁸⁹⁰ⁱ†]", "", word.replace("(!)", "").replace("°", "").replace("ç", "c").replace("Ç", "C"))
    core = re.sub(r'^[\(\[»„"\'.,;:]+|[\)\]«"\'.,;:?!*0-9]+$', "", word)
    if not core:
        return False
    return bool(re.search(r"[Ѐ-ӿͰ-Ͽ]|[|\\{}<>=+~^_$%&#@§]", core)
                or (re.search(r"[^\W\d_]\d|\d[^\W\d_]", core) and not re.fullmatch(r"[MCDLXVI0°o]+", core))
                or re.search(r"\w[^\w\-'’.()\[\]/]\w", core)
                or re.search(r"[a-zčćšžđ][A-ZČĆŠŽĐ]", core)
                or re.search(r"[äöëïÿâêîôûÄÖåøñß•]", core))


def documents(volume):
    path = ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl"
    return {d["id"]: d for d in map(json.loads, path.open(encoding="utf-8"))}


def candidates(volume, field, every=False):
    """Open flags that look wrong: visibly broken, or doubted by every reading and rare."""
    docs = documents(volume)
    with (ROOT / "data" / "review" / f"uncertain_vol{volume:02d}.csv").open(encoding="utf-8", newline="") as f:
        flags = list(csv.DictReader(f))
    cyrillic = {r["id"] for r in flags if r["reason"] == "cyrillic_text_unreliable"}
    if field in ("text", "footnotes"):   # Cyrillic the OCR read as Latin letters (XII): not detected, but listed
        with (ROOT / "data" / "manual" / "non_latin.csv").open(encoding="utf-8", newline="") as f:
            cyrillic |= {r["id"] for r in csv.DictReader(f)}
    frequency = collections.Counter(key(w) for d in docs.values() if d["id"] not in cyrillic
                                    for w in d[field].split())
    with (ROOT / "data" / "manual" / f"ocr_corrections_vol{volume:02d}.csv").open(encoding="utf-8", newline="") as f:
        read = {(r["id"], r["position"]) for r in csv.DictReader(f)
                if r["field"] == field and r["rule"] == "checked_on_scan"}
    seen, chosen = set(), []
    for r in flags:
        at = (r["id"], r["position"])
        if r["field"] != field or r["id"] in cyrillic or at in seen or at in read:
            continue
        word = r["word"]
        rare = every and r["level"] == "high" or r["level"] == "high" and not re.fullmatch(r"[\W\d_]*", word) and (
            field in ("source_note", "date_text") or frequency[key(word)] < 4 or len(key(word)) < 2)
        if broken(word) or rare:
            seen.add(at)
            chosen.append({"id": r["id"], "field": field, "position": int(r["position"]), "word": word,
                           "raw": docs[r["id"]][field].split()[int(r["position"])],
                           "page": int(r["pdf_page"] or docs[r["id"]]["pdf_page"])})
    # words that look broken although the two OCR readings never disagreed about them
    with (ROOT / "data" / "manual" / f"ocr_corrections_vol{volume:02d}.csv").open(encoding="utf-8", newline="") as f:
        fixes = {(r["id"], int(r["position"])): r for r in csv.DictReader(f) if r["field"] == field}
    for d in docs.values():
        if d["id"] in cyrillic:
            continue
        for position, raw in enumerate(d[field].split()):
            fix = fixes.get((d["id"], position))
            if (d["id"], str(position)) in seen or (fix and fix["rule"] == "checked_on_scan"):
                continue
            word = fix["new"] if fix and fix["accept"] == "1" else raw
            if broken(word):
                chosen.append({"id": d["id"], "field": field, "position": position, "word": word, "raw": raw,
                               "page": int(d["pdf_page"]), "span": 20})
    return docs, chosen


def as_split(words):
    """The PDF's words written as 01_split.py stores them from Vol. XV on (round brackets, plain hyphens, no specks)."""
    out = []
    for w in words:
        text = re.sub(r"(?<=[^\W\d_])[*=^~«\-­]+$", "-", w[4]).replace("<", "(").replace(">", ")")
        text = re.sub(r",[-•■]+$", ";", text)
        text = re.sub(r"^[•\\~■]+(?=\w)|(?<=\w)[•\\~■]+$", "", re.sub(r"^[\^€{](?=\w)", "(", text))
        if text:
            out.append((*w[:4], text, *w[5:]))
    return out


def tesseract_words(volume, number):
    """The cached Tesseract words of a page, in the form of the PDF's words; the italic lines of XV come from them."""
    path = ROOT / "sources" / "ocr" / f"vol{volume:02d}" / f"p{number:04d}.tsv"
    if not path.exists():
        return []
    out = []
    for row in path.read_text(encoding="utf-8").splitlines()[1:]:
        c = row.split("\t")
        if len(c) == 12 and c[11].strip():
            x, y, w, h = (int(v) * 72 / 300 for v in c[6:10])
            out.append((x, y, x + w, y + h, re.sub(r"(?<=\w)[=\-]+$", "-", c[11].strip()), 0))
    return out


def locate(item, tokens, pages):
    """The boxes of a word on the scan, matched with its neighbours on nearby pages."""
    raw, before, after = item["raw"], item["before"], item["after"]
    best, score = None, 0
    first = item["page"]
    # a long charter (XII/499) runs on for several pages after its first one
    for number in (first, first - 1, *range(first + 1, first + item.get("span", 8) + 1)):
        words = pages(number)
        for i, w in enumerate(words):
            text, boxes = w[4], [w]
            if text == raw and re.search(r"[-­¬]$", text) and i + 1 < len(words):
                boxes = [w, words[i + 1]]
            if text != raw:
                # a word divided at the end of a line
                if i + 1 < len(words) and raw.startswith(text.rstrip("-­¬")) and len(text) > 1 \
                        and text.rstrip("-­¬") + words[i + 1][4] == raw:
                    boxes = [w, words[i + 1]]
                # or at the foot of the page: the rest is among the first words of the next one
                # (block number -1 marks a box on the next page)
                elif i + 1 == len(words) and re.search(r"[-­¬]$", text) and len(text) > 2 \
                        and raw.startswith(text.rstrip("-­¬")) and any(
                            text.rstrip("-­¬") + n[4] == raw for n in pages(number + 1)[:15]):
                    rest = next(n for n in pages(number + 1)[:15] if text.rstrip("-­¬") + n[4] == raw)
                    boxes = [w, (*rest[:5], -1)]
                else:
                    continue
            near = {x[4] for x in words[max(0, i - 6):i]}, {x[4] for x in words[i + 1:i + 8]}
            found = 1 + sum(t in near[0] for t in before) + sum(t in near[1] for t in after)
            if found > score:
                best, score = (number, boxes), found
        if score > 3:
            break
    return best


def sheets(volume, pdf_path, field, out, every=False):
    docs, chosen = candidates(volume, field, every)
    pdf = pymupdf.open(pdf_path)
    cache = {}

    def pages(number):
        if number not in cache:
            cache[number] = pdf[number - 1].get_text("words") if 0 < number <= pdf.page_count else []
            if volume in FIELDS_FROM_TESSERACT:
                cache[number] = as_split(cache[number])
        return cache[number]

    second = {}

    def second_pages(number):
        if number not in second:
            second[number] = tesseract_words(volume, number)
        return second[number]

    items, missing = [], []
    for item in chosen:
        tokens = docs[item["id"]][field].split()
        i = item["position"]
        item["before"], item["after"] = tokens[max(0, i - 3):i], tokens[i + 1:i + 4]
        if volume in FIELDS_FROM_TESSERACT and field in ("regest_hr", "source_note", "date_text"):
            found = locate(item, tokens, second_pages) or locate(item, tokens, pages)
        else:
            found = locate(item, tokens, pages) or (locate(item, tokens, second_pages) if volume in FIELDS_FROM_TESSERACT else None)
        if found:
            item["found"], boxes = found
            item["boxes"] = [list(b[:4]) + [item["found"] + (1 if b[5] == -1 else 0)] for b in boxes]
            items.append(item)
        else:
            missing.append(item)
    out.mkdir(parents=True, exist_ok=True)
    per, images = COLS * ROWS, {}
    for sheet in range((len(items) + per - 1) // per):
        doc = pymupdf.open()
        page = doc.new_page(width=COLS * CELL_W, height=ROWS * CELL_H)
        page.insert_font(fontname="a", fontfile=FONT)
        for n, item in enumerate(items[sheet * per:(sheet + 1) * per]):
            col, row = n // ROWS, n % ROWS
            x, y = col * CELL_W, row * CELL_H
            scans = [pdf[b[4] - 1] for b in item["boxes"]]
            boxes = [pymupdf.Rect(b[:4]) for b in item["boxes"]]
            if len(boxes) == 1 and re.search(r"[-­¬]$", item["raw"]) is None:
                half = max(boxes[0].width / 2 + 38, 80)
                middle = (boxes[0].x0 + boxes[0].x1) / 2
                clips = [pymupdf.Rect(middle - half, boxes[0].y0 - 2.5, middle + half, boxes[0].y1 + 2.5)]
            else:                       # both halves of a divided word, side by side
                clips = [pymupdf.Rect(bx.x0 - (22 if i == 0 else 4), bx.y0 - 2.5, bx.x1 + (4 if i == 0 else 22), bx.y1 + 2.5)
                         for i, bx in enumerate(boxes)]
            scale = min((CELL_W - 195) / sum(c.width + 4 for c in clips), (CELL_H - 6) / max(c.height for c in clips))
            left = x + 34
            for clip, box, scan in zip(clips, boxes, scans):
                pix = scan.get_pixmap(matrix=pymupdf.Matrix(scale * 1.6, scale * 1.6), clip=clip, colorspace=pymupdf.csGRAY)
                place = pymupdf.Rect(left, y + 3, left + clip.width * scale, y + 3 + clip.height * scale)
                page.insert_image(place, pixmap=pix)
                page.draw_line((place.x0 + (box.x0 - clip.x0) * scale, place.y1 + 1),
                               (place.x0 + (box.x1 - clip.x0) * scale, place.y1 + 1), color=(.85, 0, 0), width=2)
                left = place.x1 + 4 * scale
            page.insert_text((x + 3, y + 28), str(n + 1), fontname="a", fontsize=13, color=(0, 0, .8))
            page.insert_text((x + CELL_W - 150, y + 29), item["word"][:19], fontname="a", fontsize=17)
            page.draw_line((x, y + CELL_H), (x + CELL_W, y + CELL_H), color=(.75, .75, .75), width=.5)
        for col in range(1, COLS):
            page.draw_line((col * CELL_W, 0), (col * CELL_W, ROWS * CELL_H), color=(.4, .4, .4), width=1)
        page.get_pixmap(dpi=72).save(str(out / f"{field}_{sheet + 1:03d}.png"))
        images[sheet + 1] = [{k: item[k] for k in ("id", "field", "position", "word", "raw")}
                             for item in items[sheet * per:(sheet + 1) * per]]
    (out / f"index_{field}.json").write_text(json.dumps({"sheets": images, "missing": missing}, ensure_ascii=False),
                                             encoding="utf-8")
    print(f"{field}: {len(chosen)} words, {len(items)} found on the scan, {len(missing)} not found, "
          f"{len(images)} sheets")


def record(volume, answers, out):
    blocks, head = {}, None
    for line in answers.read_text(encoding="utf-8").splitlines():
        if line.startswith("@"):
            field, sheet = line[1:].split()
            head = (field, sheet)
            blocks[head] = {}
        elif line.strip():
            number, _, reading = line.strip().partition(" ")
            blocks[head][int(number)] = reading.strip()
    path = ROOT / "data" / "manual" / f"ocr_corrections_vol{volume:02d}.csv"
    with path.open(encoding="utf-8", newline="") as f:
        rows = {(r["id"], r["field"], int(r["position"])): r for r in csv.DictReader(f)}
    counts = collections.Counter()
    for (field, sheet), said in blocks.items():
        cells = json.loads((out / f"index_{field}.json").read_text(encoding="utf-8"))["sheets"][sheet]
        if any(n < 1 or n > len(cells) for n in said):
            raise SystemExit(f"{field} {sheet}: no such cell")
        for n, cell in enumerate(cells, 1):
            reading = said.get(n)
            if reading == "?":
                counts["unreadable, still flagged"] += 1
                continue
            new = cell["word"] if reading is None else "" if reading == "-" else reading
            plain = new.translate(LOOKALIKE)        # Cyrillic letters that look Latin on the sheet
            if not re.search("[Ѐ-ӿ]", plain):
                new = plain
            counts["right as it was" if new == cell["word"] else "changed"] += 1
            at = (cell["id"], field, cell["position"])
            rows[at] = {"id": cell["id"], "field": field, "position": cell["position"],
                        "old": cell["raw"], "new": new, "rule": "checked_on_scan", "accept": "1"}
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "field", "position", "old", "new", "rule", "accept"],
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows.values())
    print(dict(counts))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "sheets":
        sheets(int(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5]), "--all-high" in sys.argv)
    else:
        record(int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]))
