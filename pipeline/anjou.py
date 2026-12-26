"""Match CDC charters to the regests of the local Anjou-kori oklevéltár volumes, before the browser.

    python pipeline/anjou.py match [--volume 10] [--new] [--all]   candidates per charter
    python pipeline/anjou.py show 18 608                           the text of one regest (Anjou XVIII no. 608)
    python pipeline/anjou.py list                                  the Anjou PDFs found and their regests

The regests are read from the PDFs in sources/secondary (text cached by pdfgrep). Three kinds of match:
  cited    the regest cites the CDC itself: "K.: Smič. X. 154–155. (101. szám)" = CDC X no. 101
  page     it cites a CDC page without the number: the charters starting on that page and the one before
  archive  the regest and the charter (CDC source note, DL number or charter_images.csv) share a DL/DF number;
           a number of a codex or collection (held by more than two) counts only with the same day (archive+date)
  date     same day; listed only with at least two shared name forms, strongest first (weak: read it)
--new leaves out charters that already cite an Anjou volume; --all also shows date matches with one shared name.
The list goes to data/review/anjou_vol<NN>.csv. These are leads, not findings: read the regest
(`show`, then the page) before anything is cited, as in the volume-search skill. The CSV holds no
regest text, only numbers, so it can be committed.
Anjou volumes not in sources/ (most of them: Hungaricana Library) are not covered.
"""
import argparse
import collections
import csv
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # also when run with python -I
from pdfgrep import SOURCES, pages                             # noqa: E402
from show import database                                      # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "review"
# file name (part) -> literature key and Anjou volume number. Supplementum II is a list of additions and
# corrections to earlier volumes; it has no key in literature.csv yet.
# The third value is the largest step between two regest numbers read as headers (Supplementum II skips).
FILES = {"AnjouXVIII1334": ("anjou18", "18", 8), "sebok2005_anjou25": ("sebok2005", "25", 8),
         "AnjouSupplementumII": ("anjou_supp2", "S2", 12), "piti_aoklt24": ("piti2000", "24", 8),
         "AnjouXXIX1345": ("anjou29", "29", 8),
         "AOkl_XXX_1346": ("anjou30", "30", 8), "anjou33.pdf": ("anjou33", "33", 8)}
ANJOU_KEYS = re.compile(r"^(anjou\d+|anjou_supp\d|piti2000|piti2007|sebok2005)$")
MONTHS = {"jan": 1, "febr": 2, "márc": 3, "ápr": 4, "máj": 5, "jún": 6, "júl": 7, "aug": 8,
          "szept": 9, "okt": 10, "nov": 11, "dec": 12}
HEAD = re.compile(r"(?<![\d.,])(\d{1,4})([a-z]{0,2})\. ?[(\[]?(1[2-4]\d\d)\.?[)\]]?\.?,? ?"
                  r"(?:\(?(jan|febr|márc|ápr|máj|jún|júl|aug|szept|okt|nov|dec)\.? ?(\d{1,2})\.)?")
CDC = re.compile(r"Smi[cčdé]\.? ?([IVXL]+)\. ?(\d+)(?:\s?[–—-]\s?\d+)?\.?(?: ?\( ?(\d+)\.? ?sz[áa]m)?")
ARCHIVE = re.compile(r"\b(?:D[lfI1]|DL|DF|D\. ?L\.)\.? ?(?:no\.? ?)?(\d{1,3}(?:[ .]\d{3})?)\b")
NAME = re.compile(r"\b[A-Z][a-z]{4,}\b")
LONGEST = 12000         # characters; the longest regests read in XVIII and XXV are under 10 000
ROMAN = {"VIII": 8, "IX": 9, "X": 10, "XI": 11, "VII": 7}


def anjou_files():
    if not any(part in p.name for p in (SOURCES / "secondary").rglob("*.pdf") for part in FILES):
        raise SystemExit("no Anjou-kori oklevéltár PDF in sources/secondary: nothing to match")
    for pdf in sorted((SOURCES / "secondary").rglob("*.pdf")):
        for part, (key, vol, step) in FILES.items():
            if part in pdf.name:
                yield pdf, key, vol


def regests(pdf):
    """Each regest as a dict: number, page (of the PDF), year, month, day, text."""
    step = next((st for part, (_, _, st) in FILES.items() if part in pdf.name), 8)
    texts, _ = pages(pdf, ocr=False)
    joined, starts = [], []
    for i, t in enumerate(texts):
        starts.append(sum(len(x) + 1 for x in joined))
        joined.append(t)
    whole = " ".join(joined)
    found, last = [], 0
    for m in HEAD.finditer(whole):
        n = int(m.group(1))
        # regest numbers go up one at a time; a number with a letter (94j) belongs to the one before it
        if not (last < n <= last + step or (m.group(2) and n == last)):
            continue
        last = n
        page = max(i for i, s in enumerate(starts) if s <= m.start()) + 1
        found.append({"number": f"{n}{m.group(2)}", "page": page, "year": int(m.group(3)),
                      "month": MONTHS.get(m.group(4) or ""), "day": int(m.group(5)) if m.group(5) else None,
                      "start": m.start()})
    for r, nxt in zip(found, found[1:] + [None]):
        start = r.pop("start")              # the last regest would run on into the indexes: cut it
        r["text"] = whole[start:min(nxt["start"] if nxt else len(whole), start + LONGEST)]
    return found


def digits(s):
    return re.sub(r"\D", "", s or "")


def charters(con, volume):
    rows = con.execute("""SELECT d.document_id, d.printed_page, d.year, d.month, d.day, d.dl_number, d.source_note,
        coalesce(t.body, '') FROM document d LEFT JOIN text t ON t.document_id = d.document_id
        AND t.kind = 'original' WHERE d.volume_id = ?""", (f"cdc-{volume:02d}",)).fetchall()
    images = collections.defaultdict(set)
    for doc, dl in con.execute("SELECT document_id, dl_number FROM charter_image"):
        images[doc].add(digits(dl))
    out = {}
    for doc, page, y, mo, d, dl, note, body in rows:
        nums = {digits(x) for x in ARCHIVE.findall(note or "")} | images[doc] | ({digits(dl)} if dl else set())
        out[doc] = {"page": page, "date": (y, mo, d), "archive": {x for x in nums if len(x) >= 3},
                    "names": set(NAME.findall(body)) | set(NAME.findall(note or ""))}
    return out


def on_page(docs, page):
    """The charters a citation by CDC page alone may mean: those that start on it and the one before them."""
    starts = sorted((c["page"] or 0, doc) for doc, c in docs.items())
    here = [doc for p, doc in starts if p == page]
    before = [doc for p, doc in starts if p < page][-1:]
    return before + here


def near_date(date, r, days=3):
    """'same' or '±N days' when a charter's stored date is within a few days of the regest's (the edition
    misdates by a day or two: XI/137 prints 18 for 17 January), else ''."""
    try:
        a = datetime.date(*date)
        b = datetime.date(r["year"], r["month"], r["day"])
    except (TypeError, ValueError):
        return ""
    gap = abs((a - b).days)
    return "" if gap > days else ("same" if gap == 0 else f"±{gap} days")


def cited(con):
    done = collections.defaultdict(set)
    for doc, key in con.execute("SELECT document_id, key FROM charter_literature"):
        if ANJOU_KEYS.match(key):
            done[doc].add(key)
    return done


def match(a):
    con = database()
    docs = charters(con, a.volume)
    have = cited(con)
    rows = []
    files = [(pdf, key, vol, regests(pdf)) for pdf, key, vol in anjou_files()]
    # a number held by several charters or regests is a codex or a collection (Liber privilegiorum,
    # Diplomatarium Sibenicense): there it counts only with the same date
    uses = collections.Counter(n for c in docs.values() for n in c["archive"])
    for *_, rs in files:
        for r in rs:
            uses.update({digits(x) for x in ARCHIVE.findall(r["text"])})
    for pdf, key, vol, rs in files:
        for r in rs:
            text = r["text"]
            for v, page, no in CDC.findall(text):
                if ROMAN.get(v) != a.volume:
                    continue
                if no:
                    doc = f"cdc-{a.volume:02d}-{int(no):04d}"
                    if doc in docs:
                        rows.append((doc, key, vol, r, "cited", f"Smič. {v} no. {no}"))
                else:
                    for doc in on_page(docs, int(page)):
                        near = near_date(docs[doc]["date"], r)
                        rows.append((doc, key, vol, r, "page+date" if near else "page",
                                     f"Smič. {v} p. {page}, no number" + (f"; date {near}" if near else "")))
            nums = {digits(x) for x in ARCHIVE.findall(text)}
            names = set(NAME.findall(text))
            for doc, c in docs.items():
                same_day = bool(r["day"]) and c["date"] == (r["year"], r["month"], r["day"])
                both = c["archive"] & nums
                single = {n for n in both if uses[n] <= 2}
                shared = sorted(c["names"] & names)
                if single or (both and same_day and (shared or a.all)):
                    label = "archive" if single else "archive+date"
                    rows.append((doc, key, vol, r, label, "DL/DF " + ", ".join(sorted(both))
                                 + (f"; names {', '.join(shared[:6])}" if shared else "")))
                elif same_day:
                    if len(shared) >= (1 if a.all else 2):
                        rows.append((doc, key, vol, r, f"date {len(shared)}", ", ".join(shared[:8])))
    best = {}
    rank = {"cited": 0, "page+date": 0, "page": 1, "archive": 2, "archive+date": 2}
    for doc, key, vol, r, kind, why in rows:          # one line per charter and regest, the strongest kind
        k = (doc, key, r["number"])
        score = (rank.get(kind, 3), -int(kind.split()[-1]) if kind.startswith("date") else 0)
        if k not in best or score < best[k][0]:
            best[k] = (score, (doc, key, vol, r, kind, why))
    lines = sorted((v[1] for v in best.values()), key=lambda x: (x[0], x[4]))
    if a.new:
        lines = [x for x in lines if not have[x[0]]]
    OUT.mkdir(exist_ok=True)
    path = OUT / f"anjou_vol{a.volume:02d}.csv"
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["document_id", "anjou_key", "anjou_no", "pdf_page", "regest_date", "match", "why",
                    "anjou_cited_already"])
        for doc, key, vol, r, kind, why in lines:
            date = "-".join(f"{x:02d}" for x in (r["year"], r["month"], r["day"]) if x)
            w.writerow([doc, key, r["number"], r["page"], date, kind, why, " ".join(sorted(have[doc]))])
    count = collections.Counter(x[4].split()[0] for x in lines)
    docs_hit = {x[0] for x in lines}
    print(f"Vol. {a.volume}: {len(lines)} candidates for {len(docs_hit)} charters "
          f"(cited {count['cited']}, page and date {count['page+date']}, page only {count['page']}, archive {count['archive'] + count['archive+date']}, date {count['date']}); "
          f"{sum(1 for d in docs_hit if not have[d])} of these charters cite no Anjou volume yet. -> {path.relative_to(ROOT)}")
    for doc, key, vol, r, kind, why in lines:
        mark = "" if not have[doc] else "  [cites " + ",".join(sorted(have[doc])) + "]"
        print(f"{doc}  {key} no. {r['number']} (p.{r['page']})  {kind}: {why}{mark}")


def show(a):
    for pdf, key, vol in anjou_files():
        if vol.lower() == a.anjou.lower().lstrip("0") or key == a.anjou:
            for r in regests(pdf):
                if r["number"] == a.number:
                    print(f"{key} no. {r['number']}, PDF p.{r['page']}, {r['year']}-{r['month']}-{r['day']}")
                    print(r["text"])
                    return
            print(f"no regest {a.number} read in {key}")
            return
    print("no local Anjou volume", a.anjou, "- see `list`")


def listing(a):
    for pdf, key, vol in anjou_files():
        rs = regests(pdf)
        years = collections.Counter(r["year"] for r in rs).most_common(3)
        refs = sum(len(CDC.findall(r["text"])) for r in rs)
        print(f"{key:12} vol. {vol:3} {len(rs):5} regests, last no. {rs[-1]['number'] if rs else '-'}; "
              f"years {years}; CDC citations {refs}  ({pdf.relative_to(SOURCES)})")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("match")
    m.add_argument("--volume", type=int, default=10)
    m.add_argument("--new", action="store_true")
    m.add_argument("--all", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("anjou")
    s.add_argument("number")
    sub.add_parser("list")
    a = p.parse_args()
    {"match": match, "show": show, "list": listing}[a.cmd](a)


if __name__ == "__main__":
    main()
