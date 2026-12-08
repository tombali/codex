"""Which charters still have to be looked up outside, and what was found.

    python pipeline/searches.py next [10] [--volume 8]       the next charters, doubtful ones first
    python pipeline/searches.py log 08-27,08-28 SITE found|nothing|blocked [--url U] [--note TEXT]
    python pipeline/searches.py status [--volume 8]

SITE is google, books, academia, hrcak or hungaricana. The log is data/manual/charter_searches.csv.
Charters of one day and one issuer are listed together: search for them once, log them all.
This only keeps the list; the searches are made in the browser (skill volume-search).
"""
import argparse
import collections
import csv
import datetime
import re
import sys
from pathlib import Path
from urllib.parse import quote_plus

from manual import Table, charter_id
from show import database

LOG = Path(__file__).resolve().parent.parent / "data" / "manual" / "charter_searches.csv"
COLUMNS = ["document_id", "site", "result", "url", "note", "date"]
SITES = ("google", "books", "academia", "hrcak", "hungaricana")
RESULTS = ("found", "nothing", "blocked")


def logged():
    done = collections.defaultdict(set)
    if LOG.exists():
        with LOG.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["result"] != "blocked":            # a blocked search is still to be done
                    done[r["document_id"]].add(r["site"])
    return done


def names(text):
    """The proper names of a summary: the words a search can use."""
    words = re.findall(r"[A-ZČĆŠŽĐ][\wčćšžđ'’-]{2,}", " ".join((text or "").split()[1:]))
    return " ".join(list(dict.fromkeys(words))[:5])


def doubtful(con):
    found = collections.Counter()
    for name, key in (("issue_place_ids", "document_id"), ("place_mentions", "document_id")):
        table = Table(name)
        for r in map(table.row, table.records):
            if r and r.get("certainty") == "doubtful":
                found[r[key]] += 3 if name == "issue_place_ids" else 1
    table = Table("date_checks")
    for r in map(table.row, table.records):
        values = list(r.values()) if r else []
        if "doubtful" in values:
            found[values[0]] += 5
    return found


def upcoming(count, volume):
    con = database()
    done, weight = logged(), doubtful(con)
    rows = con.execute("""SELECT d.document_id, d.year, d.month, d.day, d.date_text,
        (SELECT value FROM classification c WHERE c.document_id=d.document_id AND kind='issuer'),
        (SELECT body FROM text t WHERE t.document_id=d.document_id AND kind='summary_en'),
        (SELECT body FROM text t WHERE t.document_id=d.document_id AND kind='summary_hr')
        FROM document d ORDER BY 1""").fetchall()
    groups = collections.defaultdict(list)
    for r in rows:
        if (not volume or int(r[0][4:6]) == volume) and done[r[0]] != set(SITES):
            groups[(r[1], r[2], r[3], r[5]) if r[3] else r[0]].append(r)
    order = sorted(groups.values(), key=lambda g: (-max(weight[r[0]] for r in g), g[0][0]))
    shown = 0
    for group in order:
        if shown >= count:
            break
        key, year, month, day, date_text, issuer, en, hr = group[0]
        shown += len(group)
        print(f"== {','.join(r[0][4:] for r in group)}  {date_text}  [{issuer}]  doubt {weight[key]}")
        for r in group:
            print(f"   {r[0][4:]} {(r[6] or '')[:200]}")
        left = [s for s in SITES if any(s not in done[r[0]] for r in group)]
        english, croatian = f"{names(en)} {year}", f"{names(hr)} {year}"
        urls = {"google": f"https://www.google.com/search?q={quote_plus(english)}",
                "books": f"https://www.google.com/search?udm=36&q={quote_plus(english)}",
                "academia": f"https://www.google.com/search?q={quote_plus('site:academia.edu ' + english)}",
                "hrcak": f"https://www.google.com/search?q={quote_plus('site:hrcak.srce.hr ' + croatian)}",
                "hungaricana": "https://archives.hungaricana.hu/en/charters/  (by DL/DF number or date)"}
        for site in left:
            print(f"   {site:12}{urls[site]}")
    print(f"{sum(map(len, order))} charters still to search")


def log(ids, site, result, url, note):
    if site not in SITES or result not in RESULTS:
        raise SystemExit(f"SITE: {SITES}; result: {RESULTS}")
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, COLUMNS, lineterminator="\n")
        if new:
            out.writeheader()
        for one in ids.split(","):
            out.writerow({"document_id": charter_id(one), "site": site, "result": result, "url": url or "",
                          "note": note or "", "date": datetime.date.today().isoformat()})
    print("logged", ids, site, result)


def status(volume):
    con = database()
    keys = [k for k, in con.execute("SELECT document_id FROM document") if not volume or int(k[4:6]) == volume]
    done = logged()
    print(f"{len(keys)} charters; all five sites done: {sum(done[k] == set(SITES) for k in keys)}; "
          + ", ".join(f"{s} {sum(s in done[k] for k in keys)}" for s in SITES))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("next", "log", "status"))
    p.add_argument("values", nargs="*")
    p.add_argument("--volume", type=int)
    p.add_argument("--url")
    p.add_argument("--note")
    a = p.parse_args()
    if a.command == "next":
        upcoming(int(a.values[0]) if a.values else 10, a.volume)
    elif a.command == "log" and len(a.values) == 3:
        log(*a.values, a.url, a.note)
    elif a.command == "status":
        status(a.volume)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
