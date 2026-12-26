"""Identify place names: candidates from our places, Engel and populus; coordinates; links with references.

    python pipeline/gazetteer.py open [--volume 10] [--limit 60]     names not yet identified
    python pipeline/gazetteer.py suggest NAME ... | --volume 10      candidates by spelling
    python pipeline/gazetteer.py osm "Šandrovac" ...                 coordinates from OpenStreetMap
    python pipeline/gazetteer.py add "Šandrovac" LAT LON [--hr NAME] [--precision point|area] --source TEXT
    python pipeline/gazetteer.py link 08-362 "Musinha" pl-1250 [--doubtful] [--note TEXT] [--engel]
    python pipeline/gazetteer.py links FILE       many at once: lines »16-8 16-11 | Rogoua | pl-1396 | d e | note«
                                                  (d = doubtful, e = after Engel; the place may be given by name)

A candidate is only a spelling match: accept it where the county and the charter fit, and mark it doubtful.
`--engel` records the reference (needed whenever the identification rests on Engel).
"""
import argparse
import collections
import csv
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

from manual import Table, charter_id
from show import database
from engel import POPULUS

ROOT = Path(__file__).resolve().parent.parent


def skeleton(name):
    """One spelling for medieval Latin, Hungarian and modern forms of a name."""
    name = unicodedata.normalize("NFKD", name.lower().replace("đ", "dj"))
    name = "".join(c for c in name if c.isalpha())
    for old, new in (("sch", "s"), ("cz", "c"), ("ch", "c"), ("sz", "s"), ("zs", "z"), ("cs", "c"), ("tz", "c"),
                     ("gh", "g"), ("th", "t"), ("ph", "f"), ("y", "i"), ("w", "v"), ("u", "v"), ("k", "c")):
        name = name.replace(old, new)
    name = re.sub(r"(.)\1+", r"\1", name)
    return re.sub(r"(?:ensem|ensis|ensi|ense|iensi|ae|am|vm|e|a)$", "", name) if len(name) > 5 else name


def unidentified(volume):
    table = Table("place_mentions")
    found = collections.defaultdict(list)
    for r in map(table.row, table.records):
        if r and not r["place_id"] and (not volume or int(r["document_id"][4:6]) == volume):
            found[r["as_printed"]].append(r["document_id"][4:])
    return found


def sources():
    """(source, name as the source has it, what to show) for every candidate."""
    con = database()
    # a list that is not there must stop the search: a name missing from the answer would look unidentifiable
    if not POPULUS.exists():
        raise SystemExit(f"the populus place list is missing: {POPULUS}\n"
                         "fetch data/clean/place_authority.csv from github.com/tombali/populus-early-modern-croatia")
    if not con.execute("SELECT 1 FROM engel_settlement LIMIT 1").fetchone():
        raise SystemExit("the database has no Engel settlements: is sources/secondary/engel/telepulesek.csv there? Then rebuild")
    for pid, name, hr in con.execute("SELECT place_id, name, name_hr FROM place"):
        yield "ours", name, f"{name} {pid}"
    for medieval, modern, county, kind in con.execute(
            "SELECT medieval_name, modern_name, county, kind FROM engel_settlement"):
        yield "engel", medieval, f"{medieval} = {modern or '?'} ({county} {kind})"
    with POPULUS.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            spot = f" {float(r['lat']):.3f} {float(r['lon']):.3f}" if r["lat"] else ""
            review = " needs review" if r["needs_review"] == "1" else ""
            yield "populus", r["canonical_name"], f"{r['canonical_name']} = {r['modern_place'] or '?'}{spot}{review}"


def suggest(names, per_source=3, cutoff=0.75):
    index = collections.defaultdict(list)
    for source, name, shown in sources():
        index[skeleton(name)].append((source, shown))
    for name in names:
        # the last word is usually the name itself: "terra Musinha" -> "Musinha"
        words = [w for w in name.split() if w[:1].isupper()] or name.split()
        target = skeleton(words[-1])
        taken = collections.Counter()
        print(name)
        for close in difflib.get_close_matches(target, index, n=12, cutoff=cutoff):
            for source, shown in index[close]:
                if taken[source] < per_source:
                    taken[source] += 1
                    print(f"    {source:8}{difflib.SequenceMatcher(None, target, close).ratio():.2f}  {shown}")


def osm(names):
    for i, name in enumerate(names):
        if i:
            time.sleep(1.2)
        query = urllib.parse.urlencode({"q": name, "format": "json", "limit": 4,
                                        "countrycodes": "hr,ba,rs,hu,si,at,it,me,sk,ro"})
        request = urllib.request.Request(f"https://nominatim.openstreetmap.org/search?{query}",
                                         headers={"User-Agent": "historical-gazetteer-lookup/1.0"})
        with urllib.request.urlopen(request, timeout=30) as answer:
            found = json.load(answer)
        print(name + ("" if found else ": not found"))
        for r in found:
            print(f"    {float(r['lat']):.3f} {float(r['lon']):.3f}  {r.get('type')}  {r['display_name']}")


def add(name, lat, lon, hr, precision, source):
    table = Table("places")
    rows = [table.row(r) for r in table.records if r]
    for r in rows:
        if r["name"] == name:
            raise SystemExit(f"already there: {r['place_id']} {name} {r['lat']} {r['lon']}")
    key = f"pl-{max(int(r['place_id'][3:]) for r in rows) + 1:04d}"
    table.upsert({"place_id": key, "name": name, "name_hr": hr or name, "lat": f"{float(lat):.3f}",
                  "lon": f"{float(lon):.3f}", "precision": precision, "coord_source": source}, ["place_id"])
    table.save()
    print("added", key, name)


def link(document, printed, place, doubtful, note, engel):
    key = charter_id(document)
    con = database()
    named = con.execute("SELECT name FROM place WHERE place_id=?", (place,)).fetchone()
    places = Table("places")
    named = named or next(((places.row(places.records[i])["name"],) for i in places.find({"place_id": place})), None)
    if not named:
        raise SystemExit(f"no such place: {place}")
    table = Table("place_mentions")
    if not table.find({"document_id": key, "as_printed": printed}):
        raise SystemExit(f"{key} has no mention {printed!r}")
    values = {"document_id": key, "as_printed": printed, "place_id": place}
    if doubtful:
        values["certainty"] = "doubtful"
    if note:
        values["note"] = note
    # a name may stand twice in one charter, in two roles
    for role in {table.row(table.records[i])["role"] for i in table.find({"document_id": key, "as_printed": printed})}:
        table.upsert({**values, "role": role}, ["document_id", "as_printed", "role"])
    table.save()
    print(f"linked {key} {printed} = {named[0]}")
    if engel:
        cited = Table("charter_literature")
        pair = f"{printed} = {named[0]}"
        hits = cited.find({"document_id": key, "key": "engel2021"})
        pairs = re.search(r"\((.*)\)", cited.row(cited.records[hits[0]])["used_en"]).group(1) if hits else ""
        pairs = ", ".join(dict.fromkeys([*filter(None, pairs.split(", ")), pair]))
        cited.upsert({"document_id": key, "key": "engel2021",
                      "used_en": f"identification of places ({pairs}); the match with the charter is the project’s own",
                      "used_hr": f"identifikacija mjesta ({pairs}); povezivanje s ispravom zaključak je projekta"},
                     ["document_id", "key"])
        cited.save()
        print("  Engel cited")


def links(path):
    """Every line is checked before the first one is stored."""
    places, table = Table("places"), Table("place_mentions")
    names = {r["name"]: r["place_id"] for r in (places.row(x) for x in places.records if x)}
    todo, wrong = [], []
    for line in open(path, encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        documents, printed, place, marks, note = ([x.strip() for x in line.split("|")] + ["", ""])[:5]
        place = names.get(place, place)
        if not re.fullmatch(r"pl-\d{4}", place):
            wrong.append(f"no such place: {place}")
        for document in documents.split():
            if table.find({"document_id": charter_id(document), "as_printed": printed}):
                todo.append((document, printed, place, "d" in marks, note, "e" in marks))
            else:
                wrong.append(f"{document} has no mention {printed!r}")
    if wrong:
        raise SystemExit("nothing stored:\n" + "\n".join(wrong))
    for row in todo:
        link(*row)
    print(len(todo), "linked")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("open", "suggest", "osm", "add", "link", "links"))
    p.add_argument("values", nargs="*")
    p.add_argument("--volume", type=int)
    p.add_argument("--limit", type=int, default=60)
    p.add_argument("--hr")
    p.add_argument("--precision", default="point", choices=("point", "area"))
    p.add_argument("--source")
    p.add_argument("--doubtful", action="store_true")
    p.add_argument("--note")
    p.add_argument("--engel", action="store_true")
    a = p.parse_args()
    if a.command in ("open", "suggest") and not a.values:
        found = unidentified(a.volume)
        names = sorted(found, key=lambda n: (-len(found[n]), n))
        shown = names[:a.limit]
        if a.command == "open":
            for n in shown:
                print(f"{n}  [{', '.join(found[n][:5])}]")
        else:
            suggest(shown, per_source=2, cutoff=0.85)
        print(f"{len(names)} names not identified, {len(shown)} shown")
    elif a.command == "suggest":
        suggest(a.values)
    elif a.command == "osm":
        osm(a.values)
    elif a.command == "add":
        if not a.source or len(a.values) != 3:
            raise SystemExit("add NAME LAT LON --source TEXT")
        add(*a.values, a.hr, a.precision, a.source)
    elif a.command == "links" and len(a.values) == 1:
        links(a.values[0])
    elif a.command == "link" and len(a.values) == 3:
        link(*a.values, a.doubtful, a.note, a.engel)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
