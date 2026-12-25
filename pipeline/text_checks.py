"""The checks every new volume gets, as one report. Looks at the built database; changes nothing.

    python pipeline/text_checks.py [--volume 10] [--show CHECK] [--limit 12]

A hit is something to look at, not a fault: read it (show.py, page.py) before moving or correcting anything.
Quotation, numbering and footnote checks are in validate.py (run by build.py).
"""
import argparse
import collections
import re
import sys
from pathlib import Path

from manual import Table
from show import database

ROOT = Path(__file__).resolve().parent.parent

# name -> (field, pattern, what it usually means)
PATTERNS = {
    "croatian": ("original", r"\b(?:[Mm]jesto|[Nn]ema|[Rr]iječ\w*|[Ll]istin\w+|[Rr]ukopis\w*|[Ii]zdanj\w+|[Ss]lijedi|[Ii]sprav[aeiou]\w*|[Pp]ovelj\w+|[Pp]rijepis\w*|[Pp]oleđin\w*)\b",
                 "editor's note inside the Latin"),
    "apparatus": ("original", r"\b(?:Theiner|Farlat\w*|Mon\. ?Vat|Original u|Na hrptu|Mjesto:)|„ ?„|COD\. ?DIPL",
                  "other editions, ditto marks, sheet marks"),
    "diacritics": ("original", r"\w*[čćšžđČĆŠŽĐ]\w*", "a speck on the scan, or a note (proper names are fine)"),
    "q-for-c": ("original", r"\bQ(?!u[aeiouy]|V)[a-zçčć]\w*", "Ç read as Q: look at the page"),
    "open-bracket": ("original", r"\(Slijedi[^)]*$", "the end is probably in the source note"),
    "note-lowercase": ("source_note", r"^[a-zčćšžđ].{0,80}", "tail of the charter text"),
}


def rows(con, field, volume, skip):
    if field == "original":
        found = con.execute("SELECT document_id, body FROM text WHERE kind='original' ORDER BY 1")
    else:
        found = con.execute(f"SELECT document_id, {field} FROM document ORDER BY 1")
    for key, body in found:
        if key not in skip and (not volume or int(key[4:6]) == volume):
            yield key, " ".join((body or "").split())


def twins(con, volume, skip, linked):
    """Charters sharing most of their wording: the same act printed twice, perhaps under two years."""
    shingles, where = {}, collections.defaultdict(list)
    for key, body in rows(con, "original", None, skip):
        words = re.findall(r"\w+", body.lower())
        shingles[key] = {" ".join(words[i:i + 6]) for i in range(len(words) - 5)}
        for s in shingles[key]:
            where[s].append(key)
    shared = collections.Counter()
    for keys in where.values():
        if 1 < len(keys) <= 4:                          # formulae occur everywhere
            shared.update((a, b) for i, a in enumerate(keys) for b in keys[i + 1:])
    out = []
    for (a, b), n in shared.most_common():
        small = min(len(shingles[a]), len(shingles[b]))
        if small > 30 and n / small > 0.6 and frozenset((a, b)) not in linked:
            if not volume or volume in (int(a[4:6]), int(b[4:6])):
                out.append((a, f"shares {n * 100 // small}% with {b[4:]}"))
    return out


def narrow_pages(volume):
    """Scanned pages cut off at the margin."""
    import pymupdf
    out = []
    for path in (ROOT / "sources" / "primary").glob("cdc_vol*.pdf"):
        number = int(re.search(r"vol(\d+)", path.name).group(1))
        if volume and number != volume:
            continue
        with pymupdf.open(path) as pdf:
            widths = [page.rect.width for page in pdf]
        usual = sorted(widths)[len(widths) // 2]
        out += [(f"cdc-{number:02d}", f"PDF page {i} is {w / usual:.0%} of the usual width")
                for i, w in enumerate(widths, 1) if w < usual * 0.85]
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--volume", type=int)
    p.add_argument("--show", help="print every hit of one check")
    p.add_argument("--limit", type=int, default=6)
    a = p.parse_args()
    con = database()
    skip = {r["id"] for r in map(Table("non_latin").row, Table("non_latin").records) if r}
    links = Table("charter_links")
    linked = {frozenset((r["document_id"], r["target_id"])) for r in map(links.row, links.records) if r}

    report = {}
    for name, (field, pattern, meaning) in PATTERNS.items():
        hits = []
        for key, body in rows(con, field, a.volume, skip):
            if field == "original":                     # the editor's own remarks in brackets stay
                body = re.sub(r"\((?:Vidi|Slijedi|[^()]{0,30}rukopis)[^)]*\)", "", body)
            hits += [(key, body[max(0, m.start() - 35):m.end() + 35]) for m in re.finditer(pattern, body)]
        report[name] = (meaning, hits)
    report["unfinished"] = ("text ends mid-sentence", [
        (key, "…" + body[-60:]) for key, body in rows(con, "original", a.volume, skip)
        if body and not re.search(r"[Ѐ-ӿ]", body[-80:]) and not re.search(r"[.!?)\]\"»“”'*†¹²³:;]\s*$", body)])
    report["twins"] = ("same wording, not yet linked", twins(con, a.volume, skip, linked))
    report["narrow-pages"] = ("page cut off", narrow_pages(a.volume))

    for name, (meaning, hits) in report.items():
        if a.show and name != a.show:
            continue
        charters = sorted({key for key, _ in hits})
        print(f"{name}: {len(hits)} in {len(charters)} charters ({meaning})")
        for key, text in hits if a.show else list(dict(hits).items())[:a.limit]:
            print(f"    {key[4:]}  {text}")


if __name__ == "__main__":
    main()
