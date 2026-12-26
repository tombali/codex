"""Join the letterspaced author names of the source notes (»T к a 1 č i ć,« -> »Tkalčić,«).

Usage: python pipeline/join_spaced.py 18 [--dry] [--seen]
Run after ocr_correct.py and before the scan sheets of `source_note`: the text layer gives every letter as a word.
A name is joined only when the general OCR reading of the page (sources/ocr/volNN) has it too; rows go to
data/manual/ocr_corrections_volNN.csv with rule "two_readings" (the first part gets the name, the others are blanked).
`--seen` takes also the names that only the text layer has whole, once they were looked at on the page (rule "checked_on_scan").
Runs of single letters that match no name are listed: add the name to NAMES, or read them on the sheets.
"""
import csv
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = ["id", "field", "position", "old", "new", "rule", "accept"]
NAMES = ["Tkalčić", "Fejér", "Laszowski", "Thallóczy-Barabás", "Thallóczy-Horváth", "Thallóczy", "Barabás", "Kukuljević", "Farlati",
         "Lucius", "Lucio", "Makušev", "Ljubić", "Ruich", "Ruić", "Rački", "Bulletino", "Bullettino", "Katona", "Eubel", "Wenzel",
         "Šišić", "Theiner", "Smičiklas", "Zimmermann", "Zimmerman", "Kercselich", "Krasić", "Radonić", "Gelcich", "Novak", "Katić",
         "Kostrenčić", "Barabas", "Szentpétery", "Kadlec", "Teleki", "Zichy", "Dessewffy"]
LOOK_ALIKE = str.maketrans("аеосрхкмтнвгіјсуюбАЕОСРХКМТВН1", "aeocpxkmthbrijcyocAEOCPXKMTBHl")


def bare(text):
    text = unicodedata.normalize("NFD", text.translate(LOOK_ALIKE).casefold().replace("đ", "d"))
    return "".join(c for c in text if c.isalnum())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    volume = int(sys.argv[1])
    docs = [json.loads(line) for line in (ROOT / "data" / "documents" / f"cdc_vol{volume:02d}.jsonl").open(encoding="utf-8")]
    path = ROOT / "data" / "manual" / f"ocr_corrections_vol{volume:02d}.csv"
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    by_hand = {(r["id"], r["position"]) for r in rows if r["field"] == "source_note" and r["rule"] == "checked_on_scan"}
    pages = {}

    def on_page(name, first):
        for n in range(first, first + 11):      # the note stands at the end of the charter
            if n not in pages:
                file = ROOT / "sources" / "ocr" / f"vol{volume:02d}" / f"p{n:04d}.txt"
                pages[n] = bare(file.read_text(encoding="utf-8")) if file.exists() else ""
        return any(bare(name) in pages[n] for n in range(first, first + 11))

    if not any((ROOT / "sources" / "ocr" / f"vol{volume:02d}").glob("p*.txt")):
        raise SystemExit(f"no Tesseract pages in sources/ocr/vol{volume:02d}: run ocr_check.py first")
    seen, joined, left, rules = "--seen" in sys.argv, {}, [], {}
    for d in docs:
        tokens = d["source_note"].split()
        i = 0
        while i < len(tokens):
            best = None
            if re.match(r"\W*[^\W\d_]", tokens[i]):
                for end in range(i + 2, min(len(tokens), i + 26) + 1):
                    parts = [bare(t) for t in tokens[i:end]]
                    if len(parts[-1]) > 4 or sum(map(len, parts)) > 2.2 * len(parts):
                        continue        # letterspaced names come as single letters, two or three at most
                    run = bare("".join(tokens[i:end]))
                    for name in NAMES:
                        score = difflib.SequenceMatcher(None, run, bare(name)).ratio()
                        if score >= 0.85 and run[:1] == bare(name)[:1] and (best is None or score > best[0] or score >= 0.95 and len(name) > len(best[2])):
                            best = (score, end, name)
            if best and not any((d["id"], str(k)) in by_hand for k in range(i, best[1])):
                _, end, name = best
                while end < len(tokens) and re.fullmatch(r"[,.:;]", tokens[end]):
                    end += 1
                if "".join(tokens[i:end]).translate(LOOK_ALIKE).startswith("Féjer"):
                    name = "Féjer"      # so printed in a few notes
                if on_page(name, d["pdf_page"]) or seen and best[0] == 1:
                    rules.update({(d["id"], "source_note", str(k)): "two_readings" if on_page(name, d["pdf_page"]) else "checked_on_scan" for k in range(i, end)})
                    tail = re.search(r"[,.:;]*$", tokens[end - 1]).group()
                    for k in range(i, end):
                        joined[d["id"], "source_note", str(k)] = (tokens[k], name + tail if k == i else "")
                    i = end
                    continue
                left.append((d["id"], " ".join(tokens[i:end]), f"{name}? not in the second reading"))
                i = end
                continue
            if len(tokens) - i > 3 and all(len(t.strip(",.")) == 1 and t.strip(",.").isalpha() for t in tokens[i:i + 4]):
                if not re.match(r"[A-ZŠ]\W", tokens[i] + " ") or bare(tokens[i + 1]) != "l":       # »G. L u c i o«: the initial
                    left.append((d["id"], " ".join(tokens[i:i + 12]), "no name"))
                    i += 4
            i += 1
    rows = [r for r in rows if (r["id"], r["field"], r["position"]) not in joined]
    rows += [{"id": k[0], "field": k[1], "position": k[2], "old": old, "new": new, "rule": rules[k], "accept": 1}
             for k, (old, new) in joined.items()]
    print(f"{sum(1 for _, new in joined.values() if new)} names joined ({len(joined)} parts), {len(left)} runs left")
    for item in left:
        print("  left:", *item, sep="  ")
    if "--dry" in sys.argv:
        for key, (old, new) in joined.items():
            if new:
                print("  ", key[0], key[2], new)
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
