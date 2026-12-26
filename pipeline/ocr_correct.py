"""Propose corrections to the PDF text layer where the OCR evidence is clear.

Usage: python pipeline/ocr_correct.py 8 sources/primary/cdc_vol08_1301-1320.pdf
Writes data/manual/ocr_corrections_volNN.csv. data/documents/ is not touched;
02_build_db.py applies the rows with accept=1. Reruns keep rows set to accept=0
and rows added by hand with rule "checked_on_scan".

Rules
  two_readings    Latin text: the Latin and the hrv+eng model both read the same
                  other word, well attested in the volume, while the PDF's word is
                  not. Capitalised words (names) are left alone.
  foreign_letter  An isolated word with Cyrillic or Greek letters, where both
                  models agree. Real Cyrillic passages are left alone.
  sic_mark        The editor's "(!)" read as "(l)" or "(f)".
  attested        From Vol. XV (typeface of 1934: the Latin model reads l as f, the PDF layer l as i): the hrv+eng
                  reading alone is enough where that word is well attested in the earlier volumes and the PDF's is not.
                  In the Croatian fields (read by Tesseract already): a lost č ć š ž đ, put back from the same source.
"""
import csv
import difflib
import json
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

from ocr_check import ROOT, by_document, mixed_script, run_tesseract, spans, words

MIN_ATTESTED = 3
ATTESTED_FROM = 15          # and in I-VII, against the volumes done before them (VIII-XVIII)
KNOWN_MISREADINGS = {"nee", "ilia", "ilium", "ilios", "earn", "turn", "tarn", "quern", "decern", "donee", "hue", "vei", "uei",
                     "haram", "piano", "saltern"}
JUNK = re.compile(r"[•^~*=\\€$«»'|_{}]")
COLUMNS = ["id", "field", "position", "old", "new", "rule", "accept"]


def aligned(layer, other):
    """layer index -> word at the same place in another reading (1:1 only)."""
    result = {}
    matcher = difflib.SequenceMatcher(
        None, [w["key"] for w in layer], [k for k, _ in other], autojunk=False)
    for tag, a1, a2, b1, b2 in matcher.get_opcodes():
        if tag in ("equal", "replace") and a2 - a1 == b2 - b1:
            for offset in range(a2 - a1):
                result[a1 + offset] = other[b1 + offset]
    return result


def keep_punctuation(old, new):
    """The new letters inside the old word's surrounding punctuation."""
    head = re.match(r"^[\W_]*", old).group(0)
    tail = re.search(r"[\W_]*$", old).group(0)
    core = re.sub(r"^[\W_]+|[\W_]+$", "", new)
    if tail.startswith("!") and core == old[len(head):len(old) - len(tail)] + "i":
        tail = tail[1:]         # »predict!« is »predicti«: the mark was the letter
    return head + core + tail


def similar(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def decide(word, latin, general, lexicon, cyrillic_nearby):
    old_key, old = word["key"], word["token"]
    # The editor's "(!)" (sic) is regularly read as "(l)" or "(f)".
    marked = re.fullmatch(r"(.*[^\W\d_])\([lfI1]\)([.,;:]?)", old)
    if marked:
        return f"{marked.group(1)}(!){marked.group(2)}", "sic_mark"
    if not (latin and general) or latin[0] != general[0]:
        return None
    new_key = latin[0]
    if new_key == old_key or not new_key.isalpha() or re.search(r"\w[()\[\]]|[()\[\]]\w\W*\w", old[1:-1]):
        return None
    if mixed_script(old):
        # Some charters really are in Cyrillic: only repair isolated words.
        if cyrillic_nearby or abs(len(new_key) - len(old_key)) > 1:
            return None
        if word["field"] == "text" and lexicon[new_key] < MIN_ATTESTED:
            return None
        return keep_punctuation(old, latin[1]), "foreign_letter"
    if word["field"] != "text" or not old_key.isalpha():
        return None
    if old.lstrip("([»\"'")[:1].isupper():
        return None
    # A big change of length means the two readings divided the words differently.
    if similar(old_key, new_key) < 0.5 or abs(len(new_key) - len(old_key)) > 2:
        return None
    if lexicon[new_key] < MIN_ATTESTED or lexicon[old_key] * 20 > lexicon[new_key]:
        return None
    return keep_punctuation(old, latin[1]), "two_readings"


def earlier_words(volume):
    """Word counts of the volumes done before this one, from the built database: (Latin texts, Croatian fields)."""
    latin, croatian = Counter(), Counter()
    con = sqlite3.connect(ROOT / "db" / "codex.sqlite")
    before = f"cdc-{volume:02d}"
    order = "<" if volume >= 8 else ">= 'cdc-08' AND document_id <>"       # I-VII were done after XVIII
    for body, in con.execute(f"SELECT body FROM text WHERE kind='original' AND document_id {order} ?", (before,)):
        latin.update(k for k, _ in words(body or ""))
    for body, in con.execute(f"SELECT body FROM text WHERE kind='regest_hr' AND document_id {order} ? UNION ALL "
                             f"SELECT source_note FROM document WHERE document_id {order} ?", (before, before)):
        croatian.update(k for k, _ in words(body or ""))
    con.close()
    return latin, croatian


def plain(key):
    return "".join(c for c in unicodedata.normalize("NFD", key.replace("đ", "d")) if not unicodedata.combining(c))


def attested(word, general, latin_words, accented):
    """The rule for the typeface of 1934; None where the evidence is not clear."""
    key, old = word["key"], word["token"]
    if word["field"] in ("regest_hr", "source_note"):
        better = accented.get(key)
        if not better:
            return None
        core = re.search(r"\w+(?:\W+\w+)*", old).group(0)
        if len(core) != len(better):
            return None
        # a capital inside a word is a misread italic letter (»oStecen«, »SiBenika«)
        new = better.upper() if core.isupper() and len(core) > 1 else (better[0].upper() if core[0].isupper() else better[0]) + better[1:]
        return old.replace(core, new, 1), "attested"
    if word["field"] != "text":
        return None
    bare = plain(key)                   # a speck over a Latin word: »šibi«
    if bare != key and "ç" not in key and old == old.lower() and latin_words[bare] >= MIN_ATTESTED > latin_words[key]:
        return plain(old), "attested"
    if not general or mixed_script(old):
        return None
    new_key, new = general
    # numerals and footnote figures are read on the scan; I and J are both printed (»Iadre«, »Jadre«)
    if (re.search(r"\d", old) or re.fullmatch(r"[ivxlcdm]+(mo|m|o)?", key) or re.fullmatch(r"[ivxlcdm]+(mo|m|o)?", new_key)
            or key.replace("j", "i") == new_key.replace("j", "i") and key != new_key
            or re.search(r"[^a-zA-Zç]", new_key) or key.endswith("ii") and new_key.endswith("l")):
        return None
    clean = not JUNK.search(new.strip(".,;:()"))
    if not new_key.isalpha() or not clean or re.search(r"\w[()\[\]]|[()\[\]]\w\W*\w", old[1:-1]):
        return None
    if new_key == key:                  # the same letters, with a speck inside the word in the layer
        core = old.strip(".,;:()!?-")
        if JUNK.search(core) and latin_words[key] >= MIN_ATTESTED:
            return old.replace(core, re.sub(r"^\W+|\W+$", "", new)), "attested"
        return None
    if similar(key, new_key) < 0.5 or abs(len(new_key) - len(key)) > 2:
        return None
    if latin_words[key] >= MIN_ATTESTED and key not in KNOWN_MISREADINGS:
        return None
    if latin_words[new_key] < MIN_ATTESTED or latin_words[key] * 20 > latin_words[new_key]:
        return None
    if old.lstrip("([»\"'")[:1].isupper() != new.lstrip("([»\"'")[:1].isupper():
        return None
    return keep_punctuation(old, new), "attested"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    volume, pdf_path = int(sys.argv[1]), Path(sys.argv[2])
    uses_attested = volume >= ATTESTED_FROM or volume < 8
    path = ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl"
    docs = [json.loads(line) for line in path.open(encoding="utf-8")]
    pages = range(docs[0]["pdf_page"], max(d["pdf_page"] for d in docs) + 2)

    readings = {}
    for name, languages, folder in (("latin", "lat", f"vol{volume:02d}_lat"),
                                    ("general", "hrv+eng", f"vol{volume:02d}")):
        cache = ROOT / "sources" / "ocr" / folder
        cache.mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(max_workers=os.cpu_count()) as pool:
            texts = pool.map(lambda n: run_tesseract(pdf_path, n, cache, languages), pages)
            readings[name] = {n: words(text) for n, text in zip(pages, texts)}

    layer = []
    for d in docs:
        for field in ("date_text", "regest_hr", "text", "source_note"):
            for position, token in enumerate(d[field].split()):
                for key, _ in words(token):
                    layer.append({"id": d["id"], "field": field, "position": position,
                                  "token": token, "key": key})
    if by_document(volume):              # charter by charter: seconds instead of minutes
        parts = list(spans(docs, layer))
        latin, general = {}, {}
        with ProcessPoolExecutor() as pool:
            for target, name in ((latin, "latin"), (general, "general")):
                found = pool.map(aligned, (layer[a:b] for a, b, _ in parts),
                                 ([w for n in on for w in readings[name].get(n, [])] for _, _, on in parts), chunksize=8)
                for (a, _, _), result in zip(parts, found):
                    target.update({a + i: w for i, w in result.items()})
    else:
        readings = {name: [w for n in pages for w in found[n]] for name, found in readings.items()}
        with ProcessPoolExecutor(2) as pool:    # the two alignments are independent and slow (minutes each)
            latin, general = pool.map(aligned, (layer, layer), (readings["latin"], readings["general"]))

    # Words the PDF and the Latin model read alike form the volume's own lexicon.
    lexicon = Counter(w["key"] for i, w in enumerate(layer)
                      if w["field"] == "text" and i in latin and latin[i][0] == w["key"])

    if uses_attested:
        latin_words, croatian = earlier_words(volume)
        forms = {}
        for key, n in croatian.items():
            forms.setdefault(plain(key), []).append((n, key))
        accented = {}                   # form without its accents -> the one accented form in use
        for bare, found in forms.items():
            found.sort(reverse=True)
            if found[0][1] != bare and found[0][0] >= MIN_ATTESTED and found[0][0] > 20 * croatian[bare]:
                for _, variant in found[1:]:
                    if found[0][0] > 20 * croatian[variant]:
                        accented[variant] = found[0][1]
                accented[bare] = found[0][1]

    rows = []
    for i, word in enumerate(layer):
        around = layer[max(0, i - 4):i] + layer[i + 1:i + 5]
        cyrillic_nearby = sum(mixed_script(w["token"]) for w in around) > 1
        found = decide(word, latin.get(i), general.get(i), lexicon, cyrillic_nearby)
        if uses_attested and not found and not cyrillic_nearby:
            found = attested(word, general.get(i), latin_words, accented)
        if found and found[0] != word["token"]:
            rows.append({"id": word["id"], "field": word["field"], "position": word["position"],
                         "old": word["token"], "new": found[0], "rule": found[1], "accept": 1})

    out = ROOT / "data" / "manual" / f"ocr_corrections_vol{volume:02d}.csv"
    if out.exists():
        with out.open(encoding="utf-8", newline="") as f:
            previous = list(csv.DictReader(f))
        rejected = {(r["id"], r["field"], r["position"], r["old"])
                    for r in previous if r["accept"] == "0"}
        by_hand = [r for r in previous if r["rule"] == "checked_on_scan"]
        taken = {(r["id"], r["field"], r["position"]) for r in by_hand}
        rows = [r for r in rows if (r["id"], r["field"], str(r["position"])) not in taken] + by_hand
        for row in rows:
            if (row["id"], row["field"], str(row["position"]), row["old"]) in rejected:
                row["accept"] = 0
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} corrections proposed in {len({r['id'] for r in rows})} documents")
    print(Counter(r["rule"] for r in rows), Counter(r["field"] for r in rows))
    print(Counter(f"{r['old']} -> {r['new']}" for r in rows).most_common(40))


if __name__ == "__main__":
    main()
