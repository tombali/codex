# Codex: architecture, visualisations and Engel layers

## Context
The repo `codex` is empty (README, LICENSE, .gitignore). The goal is to turn the *Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae* (CDC) and similar editions into a database with texts, translations, image links, maps and charts, along the lines of `populus-early-modern-croatia`.

## 1. Is SQLite enough? Yes
Even tens of thousands of charters with Latin text and translations is a small SQLite database. Use FTS5 for search. Store image links and file paths, not images. Store points as lat/lon and polygons as GeoJSON (or GeoPackage, which is itself SQLite). PostGIS is only worth it if several people edit live on a server.

Changes from populus:
- **Source of truth is text in git** (one JSONL file per volume plus override CSVs). SQLite is rebuilt from it and not committed.
- **Persistent IDs from the start** (e.g. `cdc-05-0123`, `pl-000123`). Positional IDs caused trouble in populus.
- **Static site still works**, but inlined JSON will not scale. Split data per volume or decade and add a prebuilt search index.

### Core tables
| Table | Holds |
|---|---|
| `edition`, `volume` | CDC, Fejér, other works; rights status |
| `document` | date from/to and as written, place of issue, type, language, authenticity (genuine, suspect, forged) |
| `witness` | original, transumpt or copy; archive; shelfmark; DL/DF number; image URL |
| `edition_ref` | the same charter printed in several editions (prevents double counting) |
| `text` | Latin, Croatian regest, translation; method (OCR, machine, human); reviewed flag; page |
| `place`, `place_mention` | authority place; spelling as written, role (issued at, object, boundary, origin) |
| `person`, `person_mention` | role: issuer, recipient, witness, official |
| `document_relation` | confirms, transcribes, forges |
| `evidence` | why a place or person was identified that way |

## 2. Pipeline
`PDF -> page text (OCR) -> split into documents by number -> parse heading, date, regest, apparatus -> extract people and places -> link to authorities -> human review -> SQLite -> site`

- **Checks:** document numbers are continuous, dates are in order, every extracted name occurs verbatim in the text, and results are compared with each volume's index of names.
- **Translations:** import published ones where they exist. Label machine translations as such and keep them separate from reviewed ones.
- **Rights:** check each volume. The older ones are likely free to reuse; the later ones may not be.
- **Git:** keep `sources/` ignored.

Reuse from populus: `pipeline/authority_lib.py` (name folding), `06_place_authority.py`, `09_person_authority.py`, `tools/corpus_index.py`, `tools/reocr_heller.py`, `web/evidence.py`, `web/js/explorer.js`, and the override and review conventions.

## 3. Images
- The [MNL DL/DF database](https://adatbazisokonline.mnl.gov.hu/adatbazis/dldf) offers charter data and images (about 319,000 reported). CDC apparatus cites DL numbers, so many documents can be linked automatically.
- Link to images rather than copying them. No reuse licence or API was seen.
- Hungaricana refused an automated fetch (403). populus's `tools/hungaricana_search.py` gets past that with a browser User-Agent. For bulk use here, ask for permission or a data export instead.
- Dalmatian material held elsewhere will often have no DL/DF image.

## 4. Maps and charts
Use MapLibre or Leaflet, because the area is much larger than populus's four counties and needs pan and zoom.

**Maps**
- Places mentioned, with a time slider
- First attestation of each settlement
- Itineraries of kings, bans and bishops from places of issue
- Reach of places of authentication (e.g. Zagreb and Čazma chapters)
- Holdings of a family or institution over time
- CDC 14th-century owners compared with Engel's 1498 owners

**Charts**
- Documents per decade by issuer, type and language
- Share of originals, copies and forgeries
- Timelines of office holders
- Network of people appearing in the same charters

All counts describe **surviving, edited charters**, not past events. Say so on the charts.

## 5. Engel2021

### What you have
`sources/secondary/engel/telepulesek.csv` (local only; its README lists the other exports): 24,218 rows, 33 columns, **no coordinates**. The seven Slavonian counties (Zagreb, Križevci, Varaždin, Virovitica, Požega, Vukovar, Srijem) have 4,431 rows, 4,387 with a modern name. The export of 2026-12-08 keeps `ő` and `ű`; the earlier one had lost them.

### Layers to extract
| Priority | Layer | Use |
|---|---|---|
| 1 | Settlements, **with geometry** | gazetteer backbone |
| 1 | County boundaries (and Križevci districts if drawn) | filtering, base map |
| 2 | Estate polygons with owners in 1382, 1439, 1498 | ownership maps |
| 3 | Rivers and waters | locating boundary descriptions |
| Skip | OpenStreetMap, SRTM | take from the originals |

The [user guide](https://www.abtk.hu/images/2021/Hirek/Tortenettudomanyi-Intezet/02.03-Arpad-haz/Engel2020_hasznalati-utmutato.pdf) mentions these contents and the 1382/1439/1498 columns. I have not seen the program's actual layer list, so the exact names need checking in its Layers panel.

### Settlement columns
- **Essential:** `KOD` (join key), `KOZEPKORI`, `NEVTO`, `NEVVALTOZ`, `D1`, `Y1910`, `MAI_NEV`, `ORSZAGKOD`, `KOZEPKOR0` (county), `TELEPULES`/`TELEPUL_1` (type), `FORRAS`
- **Useful:** `PLEBANIA`, `FOESPERES`, `MEZOVAROS`, `HETI_PIAC`, `VASAR`, `VAM`, `KOLOSTOR`, `BIRTOKOS`, `BIRTOKTORT`, `Y1498`, `Y14980`
- **Not needed for CDC:** `DIKA`, `SZAM`, `TOROK_*`, `HANE_SZAM`, `ADOEGYSEG`, `PONT`, `KOD_2`, `KOD_3`, `D`

### Three limits
1. **Coordinates.** The installed `Engel2021.db` is not a readable database, and the guide describes only table export to CSV. Check whether the program can export a layer with geometry. If not, ask the Research Centre for the Humanities (BTK) for the GIS files. Fallback: geocode `MAI_NEV` and mark the points approximate.
2. **Licence.** The guide allows non-commercial research, teaching and cultural use, with online access only for defined groups. Other use needs BTK permission, so **ask before putting Engel data on a public site** or in a public repo.
3. **Coverage.** The county list has no Dalmatian or southern Croatian counties. Those areas need other gazetteers.

## 6. Order of work
1. Repo skeleton, `CLAUDE.md`, schema, `.gitignore` for `sources/` and Engel files
2. Import `engel.csv` into `place`
3. **Pilot on one CDC volume:** OCR, split, extract; measure error rate and cost on a hand-checked sample of about 50 documents
4. Review screen and place linking
5. First map and charts
6. Remaining volumes, then other editions

## Verification
- Pilot: document count matches the volume, no gaps in numbering, sample error rates reported
- Rebuilding the database from git gives the same IDs and counts
- Foreign-key and date-range checks pass; site opens locally with map points traceable to a volume and page

## Decisions (2026-12-07)
- The site will be **public**. Engel data may be used with a reference (permission confirmed by the user,
  2026-12-08); the original CSV files are not committed.
- Translations in **English and Croatian**, after the dictionaries are in `sources/secondary`.
- Pilot: **Vol. VIII (1301-1320)**.

## CDC in HAZU DiZbi
All 18 volumes are [digitised](https://dizbi.hazu.hr/?pr=i&id=196996): 14 marked public domain, 4 in copyright.
Check each volume's mark before using it. Public-domain items may be reused with the source credited
([terms](https://dizbi.hazu.hr/?ct=&key=terms)).
Marks checked 2026-12-24: PDM for Vols II–XV; InC for Vol. I, XVI–XVIII and Supplementa I–II. The user decided (2026-12-24)
that the full texts of the InC volumes are shown too, credited to the edition.

Sources: [Engel renewal announcement](https://tti.abtk.hu/cikkek/egyeb-hirek/megujult-engel-pal-adatbazisa-a-kozepkori-magyarorszag-digitalis-atlasza), the local `Engel2021.pdf`, [MNL medieval collection](https://adatbazisokonline.mnl.gov.hu/gyujtemeny/oklevelek).
