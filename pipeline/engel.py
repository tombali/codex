"""Load the local Engel export into the database.

Engel data may be used with a reference (permission confirmed by the user, 2026-12-08). The original
CSV files stay in sources/secondary/ and are never committed.

The settlement table has no coordinates. They are borrowed by modern place name from the
populus place list (OSM / hand-placed): precision 'name' = same modern
name, 'near' = Engel describes the site relative to that village.
Used by 02_build_db.py.
"""
import csv
import io
import math
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "sources" / "secondary" / "engel" / "telepulesek.csv"
POPULUS = ROOT.parent / "populus-early-modern-croatia" / "data" / "clean" / "place_authority.csv"
# without that repo beside this one: a copy from github.com/tombali/populus-early-modern-croatia
if not POPULUS.exists():
    POPULUS = ROOT / "sources" / "secondary" / "populus" / "place_authority.csv"
# Slavonian counties as spelled in the export
COUNTIES = ("Zágráb", "Kőrös", "Varasd", "Verőce", "Pozsega", "Valkó", "Szerém")
KINDS = {"falu": "village", "puszta": "deserted", "mezővár": "market town", "vár": "castle",
         "város": "town", "birtok": "estate", "kolostor": "monastery"}


def fold(name):
    name = unicodedata.normalize("NFKD", name.lower().replace("đ", "dj"))
    return "".join(c for c in name if c.isalnum())


def base_name(modern):
    """'Obrež Ny: Vuckovac mellett' -> ('Obrež', 'near'); 'Obrež' -> ('Obrež', 'name')."""
    base = re.split(r"[:(,/]| körül| mellett| és | - |\s(?:É|D|K|Ny|NY|ÉK|ÉNy|ÉNY|DK|DNy|DNY)\b",
                    modern)[0].strip()
    return base, "name" if base == modern.strip() else "near"


def coordinates():
    """folded modern name -> (lat, lon), only where the name points to one spot."""
    if not POPULUS.exists():
        print(f"MISSING DATA: {POPULUS}: Engel's settlements get no coordinates")
        return {}
    spots = {}
    with POPULUS.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r["lat"] and r["lon"] and r["modern_place"] and r["needs_review"] != "1":
                spots.setdefault(fold(r["modern_place"]), []).append((float(r["lat"]), float(r["lon"])))
    return {name: found[0] for name, found in spots.items()
            if all(math.dist(found[0], other) < 0.05 for other in found)}


def load(con):
    if not SOURCE.exists():
        print(f"MISSING DATA: {SOURCE}: the database has no Engel settlements")
        return None
    text = SOURCE.read_bytes().decode("cp1250", "replace")
    known = coordinates()
    count = located = 0
    for row in csv.DictReader(io.StringIO(text)):
        county = row["KOZEPKOR0"]
        if not county.startswith(COUNTIES):
            continue
        base, precision = base_name(row["MAI_NEV"])
        spot = known.get(fold(base)) if base else None
        con.execute(
            "INSERT INTO engel_settlement VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (count + 1, row["KOD"], row["KOZEPKORI"], row["MAI_NEV"], county,
             KINDS.get(row["TELEPUL_1"].lower(), ""), row["PLEBANIA"], row["Y1498"],
             spot[0] if spot else None, spot[1] if spot else None,
             precision if spot else None))
        count += 1
        located += bool(spot)
    return count, located
