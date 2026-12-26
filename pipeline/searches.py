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
    python pipeline/searches.py blocked SITE [--volume 10]   that site's search addresses for its blocked charters
    python pipeline/searches.py todo                   what only the user can do (robot checks, hand downloads)
    python pipeline/searches.py todo add "TASK" [--url U] [--note 10-206,10-207]
    python pipeline/searches.py todo done 3
    python pipeline/searches.py have WORDS|URL           before downloading or citing: is the work already in literature.csv,
                                                         in sources/ (folder, file name or first pages) or in the search log?

SITE is one of SITES below. The log is data/manual/charter_searches.csv.
Charters of one day and one issuer are listed together: search for them once, log them all.
This only keeps the list; the searches are made in the browser (skill volume-search).
The sites in GROUPED (few finds: 2-6% of searches up to 2026-12-21) are searched once for the whole batch,
with the combined queries `next` prints at the end, and the result is logged for every charter of the batch.
The Internet Archive (`archive`) is searched only for doubtful, papal and Dalmatian charters (user's decision,
2026-12-23: 24 finds in 515 searches, most of them the CDC's own sources; a query takes about a minute and its
full-text search ignores OR, so it cannot be grouped). For the other charters it is not asked for.
Four topical searches fill gaps that the general sites leave (user's decision, 2026-12-23, after the count of uncited
charters: in Vol. X, 63 searched charters are mentioned nowhere, most of them coastal): each is asked only for the charters
TOPICS picks out. `serbian`: Serbian and Montenegrin journals and theses, for Serbia, Zeta, Dubrovnik (issued or kept there) and the
Montenegrin coast (42 of 43 Dubrovnik–Serbia charters in Vols. VIII–IX had no literature). `bosnian`: literature on the
Bosnian Church, for charters on Bosnia and its heretics. `zadar`: Zadar prosopography (University of Zadar journals and
theses), for acts of private persons issued in Zadar. `naples`: Italian work on the Angevin registers of Naples.
`citeform` (user's decision, 2026-12-24): the CDC citation form, »CD XI, 352« (page) or »CD XI, br. 268« (charter number), on Scholar,
Google Books, Hrčak and Academia.edu; `next` prints its queries after the batch. Every hit is read and matched to the charter's
content before it is cited (page and number get mixed up, a page holds two charters, »CD« is also Fejér and others).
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
         "mdz",            # digitale-sammlungen.de (Bavarian State Library): full text of old editions and histories
         "citeform",       # the CDC citation form (»CD XI, 352«: page or charter number) on Scholar, Books, Hrčak, Academia
         "serbian", "bosnian", "zadar", "naples")   # topical: only for the charters TOPICS picks out
RESULTS = ("found", "nothing", "blocked")
GROUPED = ("ceeol", "jstor", "researchgate", "regesta", "mdz")    # one combined search per batch
TASKS = LOG.parent / "user_tasks.csv"
SELECTIVE = ("archive", "serbian", "bosnian", "zadar", "naples")   # only for the charters selective() returns
DALMATIA = {"Zadar", "Trogir", "Dubrovnik", "Split", "Lastovo", "Hvar", "Krk", "Skradin", "Nin", "Kotor",
            "Pag (island)", "Dol (Brač)", "Šibenik", "Vrana", "Vis", "Knin", "Klis", "Bribir", "Brač (island)",
            "Korčula", "Omiš", "Rab", "Cres", "Osor", "Makarska", "Ston", "Budva", "Bar", "Ulcinj", "Venice"}


def archive_wanted(con, weight):
    """Charters still searched on the Internet Archive: doubtful date or place of issue, issued by a pope or legate, or issued in Dalmatia
    (Venice included, for its acts on Dalmatia)."""
    papal = {k for k, in con.execute("SELECT document_id FROM classification WHERE kind = 'issuer' "
                                    "AND value = 'Pope or papal legate'")}
    places = {k for k, n in con.execute("SELECT d.document_id, p.name FROM document d "
                                       "JOIN place p ON p.place_id = d.issue_place_id") if n in DALMATIA}
    return papal | places | {k for k, w in weight.items() if w >= 3}   # a doubtful date (5) or place of issue (3)


SERBIAN = re.compile(r"Serbi|Dušan|Uroš|Milutin|Dragutin|Zeta|Rascia|Raška|Montenegr|Balšić|Nemanj")
MONTENEGRO = {"Kotor", "Budva", "Bar", "Ulcinj"}
BOSNIAN = re.compile(r"Bosnia|heretic|Patarene|Kotromani")


def selective(con, weight):
    """The charters each SELECTIVE site is asked for: {site: set of document ids}."""
    summary = dict(con.execute("SELECT document_id, body FROM text WHERE kind = 'summary_en'").fetchall())
    issuer = dict(con.execute("SELECT document_id, value FROM classification WHERE kind = 'issuer'").fetchall())
    archive = dict(con.execute("SELECT document_id, value FROM classification WHERE kind = 'archive'").fetchall())
    place = dict(con.execute("SELECT d.document_id, p.name FROM document d JOIN place p ON p.place_id = d.issue_place_id"))
    return {"archive": archive_wanted(con, weight),
            "serbian": {k for k, t in summary.items() if SERBIAN.search(t or "") or place.get(k) in MONTENEGRO
                        or place.get(k) == "Dubrovnik" or archive.get(k) == "Dubrovnik"},
            "bosnian": {k for k, t in summary.items() if BOSNIAN.search(t or "")},
            "zadar": {k for k, v in issuer.items() if v == "Private persons" and place.get(k) == "Zadar"},
            "naples": {k for k, v in archive.items() if v.startswith("Naples")}}


def needed(key, wanted):
    return set(SITES) - {s for s in SELECTIVE if key not in wanted[s]}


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
            "mdz": f"https://www.digitale-sammlungen.de/en/search?query={q}",
            "serbian": g("site:doiserbia.nb.rs OR site:scindeks.ceon.rs OR site:istorijskizapisi.me"
                         " OR site:nardus.mpn.gov.rs OR site:reff.f.bg.ac.rs " + croatian),
            "bosnian": g(english + ' "Crkva bosanska" OR krstjani OR patareni OR "Bosnian Church"'),
            "zadar": g("site:morepress.unizd.hr OR site:repozitorij.unizd.hr OR site:dabar.srce.hr Zadar " + croatian),
            "naples": g(english + ' "registri angioini" OR "cancelleria angioina" OR Angioini')}


ROMAN = {7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII", 13: "XIII", 14: "XIV", 15: "XV", 16: "XVI", 17: "XVII", 18: "XVIII"}


def cdc_pages(con):
    """{document_id: (volume in Roman numerals, charter number, first page, last page)}: the page range runs to the
    next charter's first page, which may still hold the end of this one."""
    rows = con.execute("SELECT document_id, number, printed_page FROM document ORDER BY document_id").fetchall()
    out = {}
    for i, (key, number, page) in enumerate(rows):
        nxt = rows[i + 1] if i + 1 < len(rows) and rows[i + 1][0][:6] == key[:6] else None
        last = max(page or 0, (nxt[2] or 0) if nxt else (page or 0))
        out[key] = (ROMAN.get(int(key[4:6]), key[4:6]), number, page, last)
    return out


def citeform_phrases(vol, number, first, last, full=True):
    """The ways Croatian authors cite a CDC charter: »CD XI, 352« (page; also CDC, DZ, Smičiklas) or »CD XI, br. 268«
    (charter number). Google ignores the commas. full=False: only »CD XI page«, for queries that cover several charters."""
    pages = [p for p in dict.fromkeys((first, min(first + 1, last))) if p]
    out = [f'"CD {vol} {p}"' for p in pages]
    if full:
        out += [f'"CDC {vol} {first}"', f'"Smičiklas {vol} {first}"', f'"DZ {vol} {first}"', f'"CD {vol} br {number}"']
    return out


def citeform_links(keys, pages):
    """Scholar: one query per charter (or same-day group); Google Books, Hrčak and Academia.edu: several charters per query."""
    g = lambda text: f"https://www.google.com/search?q={quote_plus(text)}"
    scholar = []
    for group in keys:
        phrases = []
        for k in group:
            vol, number, first, last = pages[k]
            phrases += [x for x in citeform_phrases(vol, number, first, last) if x not in phrases]
        for i in range(0, len(phrases), 7):           # Scholar cuts long queries (about 256 characters)
            scholar.append((",".join(k[4:] for k in group),
                            "https://scholar.google.com/scholar?q=" + quote_plus(" OR ".join(phrases[i:i + 7]))))
    short = [x for group in keys for k in group for x in citeform_phrases(*pages[k], full=False)]
    short = list(dict.fromkeys(short))
    grouped = []
    for i in range(0, len(short), 7):
        q = " OR ".join(short[i:i + 7])
        grouped += [("books", f"https://www.google.com/search?udm=36&q={quote_plus(q)}"),
                    ("hrcak", g("site:hrcak.srce.hr " + q)), ("academia", g("site:academia.edu " + q))]
    low = [k[4:] for group in keys for k in group if (pages[k][2] or 0) < 20]
    return scholar, grouped, low


def print_citeform(keys, pages):
    scholar, grouped, low = citeform_links(keys, pages)
    print(f"== citeform (read every hit; cite only if the passage is about this charter): {','.join(k[4:] for g in keys for k in g)}")
    for ids, link in scholar:
        print(f"   scholar {ids:14}{link}")
    for site, link in grouped:
        print(f"   {site:22}{link}")
    if low:
        print(f"   pages below 20 drown in other »CD« (Qumran, Augustine): judge by content: {','.join(low)}")


def search_words(con):
    """The charters' rows and the word pickers the queries are made from."""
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
    # Google finds nothing at all for (A B) OR (C D) when one group has no hits (2026-12-22), and these names
    # are rare: the Google-based GROUPED sites get the rarest single name of each charter joined with OR
    plain = {w for r in rows for w in re.findall(r"\b[a-zčćšžđ]\w+", r[6] or "")}     # ordinary words
    # a name is also in the Croatian summary or the Latin text; translated words (Saints, Slavonian) are not
    single = lambda key, text, hr: next((w for w in sorted(names_all(text), key=lambda w: (common[w], -len(w)))
                                    if len(w) >= 5 and common[w] <= 3 and in_texts[w] <= 3 and w.lower() not in plain
                                    and re.search(rf"\b{re.escape(w)}\b", (hr or "") + " " + (latin.get(key) or ""))), "")
    return rows, rare, rarest, single


GOOGLE = ("ceeol", "researchgate")      # GROUPED sites searched through Google
SINGLE = GOOGLE + ("regesta",)          # their queries use the rarest single name of each charter


def grouped_links(site, en, hr, words, singles=()):
    """The combined queries of a batch for one GROUPED site: a few charters per query."""
    if site == "regesta":             # RI-OPAC has no OR at all (2026-12-22): one name per query
        return [urls(w, w)[site] for w in dict.fromkeys(w for w in singles if w)]
    if site == "mdz" or site in GOOGLE:
        words = list(dict.fromkeys(w for w in (words if site == "mdz" else singles) if w))
        return [urls(" OR ".join(words[i:i + 8]), " OR ".join(words[i:i + 8]))[site] for i in range(0, len(words), 8)]
    return [urls(" OR ".join(f"({x})" for x in en[i:i + 5] if x),
                 " OR ".join(f"({x})" for x in hr[i:i + 5] if x))[site] for i in range(0, len(en), 5)]


def upcoming(count, volume, fresh=False):
    con = database()
    done, weight = logged(), doubtful(con)
    rows, rare, rarest, single = search_words(con)
    wanted = selective(con, weight)
    groups = collections.defaultdict(list)
    for r in rows:
        if (not volume or int(r[0][4:6]) == volume) and not done[r[0]] >= needed(r[0], wanted) and not (fresh and done[r[0]]):
            groups[(r[1], r[2], r[3], r[5]) if r[3] else r[0]].append(r)
    order = sorted(groups.values(), key=lambda g: (-max(weight[r[0]] for r in g), g[0][0]))
    shown, batch_ids, batch_en, batch_hr, batch_word, batch_single, cite_groups = 0, [], [], [], [], [], []
    for group in order:
        if shown >= count:
            break
        key, year, month, day, date_text, issuer, en, hr = group[0]
        shown += len(group)
        print(f"== {','.join(r[0][4:] for r in group)}  {date_text}  [{issuer}]  doubt {weight[key]}")
        for r in group:
            print(f"   {r[0][4:]} {(r[6] or '')[:200]}")
        left = [s for s in SITES if any(s in needed(r[0], wanted) - done[r[0]] for r in group)]
        english, croatian = f"{names(en)} {year}", f"{names(hr)} {year}"
        links = urls(english, croatian)
        for site in left:
            if site not in GROUPED and site != "citeform":
                print(f"   {site:13}{links[site]}")
        if "citeform" in left:
            cite_groups.append([r[0] for r in group])
        if any(s in GROUPED for s in left):
            batch_ids += [r[0][4:] for r in group]
            batch_en.append(rare(en))
            batch_hr.append(rare(hr))
            batch_word.append(rarest(key, en))
            batch_single.append(single(key, en, hr))
    if batch_ids:
        print(f"== once for the batch ({', '.join(GROUPED)}): {','.join(batch_ids)}")
        for site in GROUPED:                                # a few charters per query: long queries find nothing
            for link in grouped_links(site, batch_en, batch_hr, batch_word, batch_single):
                print(f"   {site:13}{link}")
        none = [k for k, w in zip(batch_ids, batch_single) if not w]
        if none:
            print(f"   no rare name for {', '.join(SINGLE)} (only common names): {','.join(none)}")
    if cite_groups:
        print_citeform(cite_groups, cdc_pages(con))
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
    con = database()
    wanted, done = selective(con, doubtful(con)), logged()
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
        print("   to do: " + (", ".join(s for s in SITES if s in needed(key, wanted) - done[key]) or "nothing"))


def batch(path):
    """Log many searches from a CSV (ids,site,result,url,note); all lines are checked before any is written."""
    with (sys.stdin if path == "-" else open(path, encoding="utf-8", newline="")) as f:
        lines = [r for r in csv.DictReader(f) if r.get("ids")]
    for r in lines:
        if r["site"] not in SITES or r["result"] not in RESULTS:
            raise SystemExit(f"bad line {r}: SITE {SITES}; result {RESULTS}")
    for r in lines:
        log(r["ids"], r["site"], r["result"], r.get("url"), r.get("note"))


def blocked(volume, site=None):
    """Sites whose last word for a charter is `blocked`: one retry per site covers all of them.
    With a SITE: that site's search addresses for its blocked charters (combined queries for GROUPED sites)."""
    done, waiting = logged(), collections.defaultdict(list)
    with LOG.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            key = r["document_id"]
            if r["result"] == "blocked" and r["site"] not in done[key] and (not volume or int(key[4:6]) == volume):
                if key[4:] not in waiting[r["site"]]:
                    waiting[r["site"]].append(key[4:])
    if site:
        rows, rare, rarest, single = search_words(database())
        rows = [r for r in rows if r[0][4:] in waiting.get(site, [])]
        if site == "citeform":
            print_citeform([[r[0]] for r in rows], cdc_pages(database()))
        elif site in GROUPED:
            print(f"== {site}, once for: {','.join(r[0][4:] for r in rows)}")
            for link in grouped_links(site, [rare(r[6]) for r in rows], [rare(r[7]) for r in rows],
                                      [rarest(r[0], r[6]) for r in rows], [single(r[0], r[6], r[7]) for r in rows]):
                print(f"   {link}")
            if site in SINGLE:
                none = [r[0][4:] for r in rows if not single(r[0], r[6], r[7])]
                print(f"   no rare name (only common names): {','.join(none) or '-'}")
        else:
            seen = {}                                       # one day and one issuer: one search
            for r in rows:
                seen.setdefault((r[1], r[2], r[3], r[5]) if r[3] else r[0], []).append(r)
            for group in seen.values():
                r = group[0]
                link = urls(f"{names(r[6])} {r[1]}", f"{names(r[7])} {r[1]}")[site]
                print(f"   {','.join(x[0][4:] for x in group):20}{link}")
        print(f"{len(rows)} charters")
        return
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


def fold(text):
    """Lower case without diacritics, for matching titles and names."""
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", text.lower().replace("đ", "d")) if not unicodedata.combining(c))


def have(words):
    """Is a work already known? Matches every word (or the URL) in literature.csv, sources/ and the search log."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from pdfgrep import SOURCES, pages
    query = " ".join(words)
    url = re.sub(r"^https?://(www\.)?", "", query).rstrip("/") if "://" in query or query.startswith("www.") else None
    terms = [fold(w) for w in words if len(w) > 2] if not url else []
    match = (lambda text: url in fold(text)) if url else (lambda text: all(t in fold(text) for t in terms))
    manual = LOG.parent
    with open(manual / "literature.csv", encoding="utf-8-sig", newline="") as f:
        lit = [r for r in csv.DictReader(f) if match(" ".join(r.values()))]
    with open(manual / "charter_literature.csv", encoding="utf-8-sig", newline="") as f:
        cited = collections.Counter(r["key"] for r in csv.DictReader(f))
    print(f"literature.csv: {len(lit)}")
    for r in lit:
        print(f"  {r['key']}  (cited for {cited[r['key']]} charters)  {r['citation'][:150]}")
    keys = {fold(r["key"]) for r in lit}
    files = []
    for pdf in sorted(SOURCES.rglob("*.pdf")):
        rel = str(pdf.relative_to(SOURCES))
        if match(rel) or any(k in fold(rel) for k in keys):
            files.append((rel, "name"))
        elif not url:
            texts, _ = pages(pdf, ocr=False)
            if match(" ".join(texts[:3])):
                files.append((rel, "first pages"))
    print(f"sources/: {len(files)}")
    for rel, how in files:
        print(f"  {rel}  ({how})")
    with open(LOG, encoding="utf-8-sig", newline="") as f:
        notes = [r for r in csv.DictReader(f) if match(r["note"] + " " + r["url"])]
    print(f"search log: {len(notes)} lines" + (f", charters {', '.join(sorted({r['document_id'][4:] for r in notes})[:30])}" if notes else ""))
    for r in notes[-3:]:
        print(f"  {r['date']} {r['document_id']} {r['site']}: {r['note'][:140]}")
    if not (lit or files or notes):
        print("not known: download it, then add it with manual.py set literature")


def status(volume):
    con = database()
    keys = [k for k, in con.execute("SELECT document_id FROM document") if not volume or int(k[4:6]) == volume]
    done, wanted = logged(), selective(con, doubtful(con))
    print(f"{len(keys)} charters; all sites asked for done: {sum(done[k] >= needed(k, wanted) for k in keys)} "
          "(asked for: " + ", ".join(f"{s} {sum(k in wanted[s] for k in keys)}" for s in SELECTIVE) + "); "
          + ", ".join(f"{s} {sum(s in done[k] for k in keys)}" for s in SITES))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("next", "log", "status", "known", "batch", "blocked", "todo", "have"))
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
        blocked(a.volume, a.values[0] if a.values else None)
    elif a.command == "todo":
        todo(a.values, a.url, a.note)
    elif a.command == "have" and a.values:
        have(a.values)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
