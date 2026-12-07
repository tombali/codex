"""Sequence checks on the split volumes. Reports; never changes data.

Usage: python pipeline/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADING_INSIDE = re.compile(
    r"\b1[23]\d\d, \d{1,2}\. (?:januara|februara|marta|aprila|maja|juna|jula|"
    r"augusta|septembra|oktobra|novembra|decembra)\b")


def summarium(pdf_path):
    """number -> year from the volume's own Latin SUMMARIUM (an independent list)."""
    import fitz
    entries, inside = {}, False
    with fitz.open(pdf_path) as pdf:
        for page in pdf:
            text = page.get_text()
            inside = inside or bool(re.search(r"(?m)^SU\w{4,}\W*$", text))
            if inside:
                for n, year in re.findall(r"(?m)^(\d{1,3})[.\-] ?(1[23]\d\d)\b", text):
                    entries.setdefault(int(n), int(year))
    return entries


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for path in sorted((ROOT / "data" / "documents").glob("*.jsonl")):
        docs = [json.loads(line) for line in path.open(encoding="utf-8")]
        numbers = [d["number"] for d in docs]
        gaps = sorted(set(range(1, max(numbers) + 1)) - set(numbers))
        backwards = [d["number"] for p, d in zip(docs, docs[1:])
                     if p["year"] and d["year"] and d["year"] < p["year"]]
        merged = [d["number"] for d in docs
                  if HEADING_INSIDE.search(d["text"] + " " + d["source_note"])]
        longest = sorted(docs, key=lambda d: -len(d["text"]))[:5]
        print(path.name)
        print(f"  documents {len(docs)}, highest number {max(numbers)}")
        print(f"  duplicate numbers {len(numbers) - len(set(numbers))}")
        print(f"  missing numbers {len(gaps)}: {gaps}")
        print(f"  year goes backwards at: {backwards}")
        print(f"  possible second heading inside: {merged}")
        volume = int(re.search(r"vol(\d+)", path.name).group(1))
        for pdf_path in (ROOT / "sources" / "primary").glob(f"cdc_vol{volume:02d}_*.pdf"):
            listed = summarium(pdf_path)
            by_number = {d["number"]: d for d in docs}
            both = [n for n in listed if n in by_number]
            differ = [n for n in both if by_number[n]["year"] != listed[n]]
            print(f"  summarium: {len(listed)} entries read, {len(both)} matched by number, "
                  f"{len(both) - len(differ)} with the same year; differ: {differ}")
        print("  longest:", [(d["number"], d["pdf_page"], len(d["text"])) for d in longest])


if __name__ == "__main__":
    main()
