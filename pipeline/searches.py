"""Which charters still have to be looked up outside, and what was found.

    python pipeline/searches.py next [10] [--volume 8] [--fresh]   the next charters, doubtful ones first
                                                              (--fresh: only charters not searched at all)
    python pipeline/searches.py log 08-27,08-28 SITE found|nothing|blocked [--url U] [--note TEXT]
    python pipeline/searches.py status [--volume 8]
    python pipeline/searches.py known 10-390,10-117      what is already recorded: literature, date checks, finds
    python pipeline/searches.py batch FILE               log many lines at once; FILE is a CSV with the columns
                                                         ids,site,result,url,note (ids may be 10-1,10-2; "-" = stdin)
    python pipeline/searches.py blocked [--volume 10]    sites logged blocked and not done since, by site: retry
                                                         each site once for all its charters
    python pipeline/searches.py todo                     what only the user can do (robot checks, hand downloads)
    python pipeline/searches.py todo add "TASK" [--url U] [--note 10-206,10-207]
    python pipeline/searches.py todo done 3

SITE is one of SITES below. The log is data/manual/charter_searches.csv.
Charters of one day and one issuer are listed together: search for them once, log them all.
This only keeps the list; the searches are made in the browser (skill volume-search).
The sites in GROUPED (few finds: 2-6% of searches up to 2026-12-21) are searched once for the whole batch,
with the combined queries `next` prints at the end, and the result is logged for every charter of the batch.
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
SITES = ("google", "books", "scholar", "academia", "hrcak", "hungaricana",
         "library",        # Hungaricana Library: Hungarian journals and editions (Anjou-kori oklevéltár, Századok)
         "ceeol", "jstor",  # journals not on Hrčak
         "archive",        # Internet Archive full text: older editions (Theiner, Farlati, Lucius, Fejér)
         "fullview",       # Google Books, full view only
         "repositories",   # Croatian theses and papers: Dabar, FFZG darhiv, CROSBI, university repositories
         "researchgate",   # ResearchGate and CORE: PDFs behind Academia's login
         "regesta",        # RI-OPAC (Regesta Imperii): literature on the Middle Ages, papal and royal acts
         "mdz")            # digitale-sammlungen.de (Bavarian State Library): full text of old editions and histories
RESULTS = ("found", "nothing", "blocked")
GROUPED = ("ceeol", "jstor", "researchgate", "regesta", "mdz")    # one combined search per batch
TASKS = LOG.parent / "user_tasks.csv"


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


def names_all(text):
    """Every proper name of a summary (the rarest ones make the batch queries)."""
    return list(dict.fromkeys(re.findall(r"[A-ZČĆŠŽĐ][\wčćšžđ'’-]{2,}", " ".join((text or "").split()[1:]))))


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


def urls(english, croatian):
    q, h = quote_plus(english), quote_plus(croatian)
    g = lambda text: f"https://www.google.com/search?q={quote_plus(text)}"
    return {"google": g(english),
            "books": f"https://www.google.com/search?udm=36&q={q}",
            "scholar": f"https://scholar.google.com/scholar?q={q}",
            "academia": g("site:academia.edu " + english),
            "hrcak": g("site:hrcak.srce.hr " + croatian),
            "hungaricana": "https://archives.hungaricana.hu/en/charters/  (by DL/DF number or date)",
            "library": f"https://library.hungaricana.hu/en/search/results/?query={q}",
            "ceeol": g("site:ceeol.com " + english),
            "jstor": f"https://www.jstor.org/action/doBasicSearch?Query={q}",
            "archive": f"https://archive.org/search?query={q}&sin=TXT",
            "fullview": f"https://www.google.com/search?udm=36&tbs=bkv:f&q={q}",
            "repositories": g("site:dabar.srce.hr OR site:darhiv.ffzg.unizg.hr OR site:crosbi.znanstvenici.hr"
                              " OR site:repozitorij.unizg.hr OR site:repozitorij.unicath.hr " + croatian),
            "researchgate": g("site:researchgate.net OR site:core.ac.uk " + english),
            "regesta": f"http://opac.regesta-imperii.de/lang_en/suche.php?qs={q}",
            "mdz": f"https://www.digitale-sammlungen.de/en/search?query={q}"}


def upcoming(count, volume, fresh=False):
    con = database()
    done, weight = logged(), doubtful(con)
    rows = con.execute("""SELECT d.document_id, d.year, d.month, d.day, d.date_text,
        (SELECT value FROM classification c WHERE c.document_id=d.document_id AND kind='issuer'),
        (SELECT body FROM text t WHERE t.document_id=d.document_id AND kind='summary_en'),
        (SELECT body FROM text t WHERE t.document_id=d.document_id AND kind='summary_hr')
        FROM document d ORDER BY 1""").fetchall()
    common = collections.Counter(w for r in rows for w in set(names_all(r[6])))
    rare = lambda text: " ".join(sorted(names_all(text), key=lambda w: (common[w], -len(w)))[:2])
    latin = dict(con.execute("SELECT document_id, body FROM text WHERE kind='original'").fetchall())
    in_texts = collections.Counter(w for body in latin.values() for w in set(re.findall(r"\w+", body or "")))
    # MDZ reads (A B) OR (C D) wrongly: it gets single words, the rarest name of each charter that is spelt the same
    # in its Latin text (old editions have only the Latin forms) and rare there (in at most 3 texts)
    rarest = lambda key, text: next((w for w in sorted(names_all(text), key=lambda w: (common[w], -len(w)))
                                     if len(w) >= 5 and in_texts[w] <= 3 and re.search(rf"\b{re.escape(w)}\b", latin.get(key) or "")), "")
    groups = collections.defaultdict(list)
    for r in rows:
        if (not volume or int(r[0][4:6]) == volume) and done[r[0]] != set(SITES) and not (fresh and done[r[0]]):
            groups[(r[1], r[2], r[3], r[5]) if r[3] else r[0]].append(r)
    order = sorted(groups.values(), key=lambda g: (-max(weight[r[0]] for r in g), g[0][0]))
    shown, batch_ids, batch_en, batch_hr, batch_word = 0, [], [], [], []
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
        links = urls(english, croatian)
        for site in left:
            if site not in GROUPED:
                print(f"   {site:13}{links[site]}")
        if any(s in GROUPED for s in left):
            batch_ids += [r[0][4:] for r in group]
            batch_en.append(rare(en))
            batch_hr.append(rare(hr))
            batch_word.append(rarest(key, en))
    if batch_ids:
        print(f"== once for the batch ({', '.join(GROUPED)}): {','.join(batch_ids)}")
        for i in range(0, len(batch_en), 5):               # a few charters per query: long queries find nothing
            english = " OR ".join(f"({x})" for x in batch_en[i:i + 5] if x)
            links = urls(english, " OR ".join(f"({x})" for x in batch_hr[i:i + 5] if x))
            for site in GROUPED:
                if site != "mdz":
                    print(f"   {site:13}{links[site]}")
        words = list(dict.fromkeys(w for w in batch_word if w))
        for i in range(0, len(words), 8):
            print(f"   {'mdz':13}{urls(' OR '.join(words[i:i + 8]), '')['mdz']}")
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


def known(ids):
    """Everything already recorded for these charters, so a search does not repeat old work."""
    root = LOG.parent
    def rows(name):
        path = root / f"{name}.csv"
        if not path.exists():
            return []
        with path.open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    literature, checks, finds = rows("charter_literature"), rows("date_checks"), rows("charter_searches")
    for one in ids.split(","):
        key = charter_id(one)
        print(f"== {key}")
        for r in checks:
            if r.get("id") == key:
                print(f"   date: {r.get('status')}: {(r.get('note_en') or '')[:300]}")
        for r in literature:
            if r["document_id"] == key:
                print(f"   lit {r['key']} {r['pages']}: {(r['used_en'] or '')[:160]}")
        sites = collections.defaultdict(list)
        for r in finds:
            if r["document_id"] == key:
                sites[r["site"]].append(r)
        print("   searched: " + ", ".join(f"{s}:{'/'.join(sorted({x['result'][0] for x in v}))}"
                                         for s, v in sites.items()))
        for s, v in sites.items():
            for r in v:
                if r["result"] == "found" and r["note"]:
                    print(f"   {s}: {r['note'][:200]}")
        print("   to do: " + (", ".join(s for s in SITES if s not in logged()[key]) or "nothing"))


def batch(path):
    """Log many searches from a CSV (ids,site,result,url,note); all lines are checked before any is written."""
    with (sys.stdin if path == "-" else open(path, encoding="utf-8", newline="")) as f:
        lines = [r for r in csv.DictReader(f) if r.get("ids")]
    for r in lines:
        if r["site"] not in SITES or r["result"] not in RESULTS:
            raise SystemExit(f"bad line {r}: SITE {SITES}; result {RESULTS}")
    for r in lines:
        log(r["ids"], r["site"], r["result"], r.get("url"), r.get("note"))


def blocked(volume):
    """Sites whose last word for a charter is `blocked`: one retry per site covers all of them."""
    done, waiting = logged(), collections.defaultdict(list)
    with LOG.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            key = r["document_id"]
            if r["result"] == "blocked" and r["site"] not in done[key] and (not volume or int(key[4:6]) == volume):
                if key[4:] not in waiting[r["site"]]:
                    waiting[r["site"]].append(key[4:])
    for site, keys in sorted(waiting.items(), key=lambda kv: -len(kv[1])):
        print(f"{site:13}{len(keys):4}  {','.join(keys)}")
    if not waiting:
        print("nothing blocked")


def todo(values, url, note):
    """The list of what only the user can do: data/manual/user_tasks.csv."""
    table = Table(TASKS.name)
    rows = [table.row(r) for r in table.records if r]
    if values[:1] == ["add"] and len(values) == 2:
        number = str(max((int(r["id"]) for r in rows), default=0) + 1)
        table.upsert({"id": number, "added": datetime.date.today().isoformat(), "task": values[1],
                      "url": url or "", "charters": note or "", "status": "open", "done": ""}, ["id"])
        table.save()
        print("added", number)
    elif values[:1] == ["done"] and len(values) == 2:
        if table.upsert({"id": values[1], "status": "done", "done": datetime.date.today().isoformat()}, ["id"]) != "changed":
            raise SystemExit(f"no task {values[1]}")
        table.save()
        print("done", values[1])
    elif not values:
        open_ = [r for r in rows if r["status"] == "open"]
        for r in open_:
            print(f"{r['id']:>3}  {r['task']}" + (f"\n     {r['url']}" if r["url"] else "")
                  + (f"  [{r['charters']}]" if r["charters"] else ""))
        print(f"{len(open_)} open")
    else:
        raise SystemExit(__doc__)


def status(volume):
    con = database()
    keys = [k for k, in con.execute("SELECT document_id FROM document") if not volume or int(k[4:6]) == volume]
    done = logged()
    print(f"{len(keys)} charters; all {len(SITES)} sites done: {sum(done[k] == set(SITES) for k in keys)}; "
          + ", ".join(f"{s} {sum(s in done[k] for k in keys)}" for s in SITES))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("next", "log", "status", "known", "batch", "blocked", "todo"))
    p.add_argument("values", nargs="*")
    p.add_argument("--volume", type=int)
    p.add_argument("--url")
    p.add_argument("--note")
    p.add_argument("--fresh", action="store_true")
    a = p.parse_args()
    if a.command == "next":
        upcoming(int(a.values[0]) if a.values else 10, a.volume, a.fresh)
    elif a.command == "log" and len(a.values) == 3:
        log(*a.values, a.url, a.note)
    elif a.command == "known" and len(a.values) == 1:
        known(a.values[0])
    elif a.command == "batch" and len(a.values) == 1:
        batch(a.values[0])
    elif a.command == "status":
        status(a.volume)
    elif a.command == "blocked":
        blocked(a.volume)
    elif a.command == "todo":
        todo(a.values, a.url, a.note)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
