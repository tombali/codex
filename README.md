# codex

Medieval charters from the *Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae* (ed.
T. Smičiklas and others) and other editions turned into a database and a website with maps, charts and charter pages,
in Croatian and English.

The aim is the whole Middle Ages: every volume of the *Codex diplomaticus* and the other editions of
medieval charters from Croatia, Dalmatia and Slavonia, from the earliest documents to the end of the
period. Volumes are added one at a time; the 14th-century volumes below are only the first.

**Work in progress.** The website is not published yet. The text comes from OCR and has not been
reviewed by a person, so check it against the printed edition before you quote it.

## What is in it

| Volume | Charters | Years in the edition | State |
|---|---|---|---|
| VIII | 475 | 1301–1320 | ready for the website |
| IX | 474 | 1321–1331 | ready for the website |
| X | 474 | 1332–1342 | ready for the website |
| XI | 487 | 1342–1350 | ready for the website |
| XII | 499 | 1351–1359 | ready for the website |
| XIII | 425 | 1360–1366 | ready for the website |
| XIV | 434 | 1367–1373 | ready for the website |
| XV | 309 | 1374–1378 | ready for the website |
| XVI | 430 | 1379–1385 | ready for the website |
| XVII | 442 | 1386–1394 | ready for the website |
| XVIII | 358 | 1395–1399 | ready for the website |

That is 4,807 charters (25 December 2026). Some have been redated and fall outside their volume's years
(XIV/435 is of 1273), and four in Vol. XIV are undated. The remaining volumes, I–VII and Supplementa I–II, are still
to come. Each volume goes through five stages: text, dates, summaries and places, a blind second reading of a sample, and
publication. A search of the literature for each charter has been started for Vols. X and XI and goes on
when every volume has been through these stages. The state of each volume is in
[docs/volumes](docs/volumes).

- Charter texts, mostly Latin; summaries in English and Croatian written by machine from those texts
  (unreviewed), with the editor's own summary as printed. The charters themselves are not translated.
- Maps of where charters were written, comparisons by period and issuer, charts, and a searchable
  list.
- Connections between where charters were written and what they concern, and chains of confirmations
  and transcripts.
- Boundary walks of selected charters, drawn as schemas.
- Links to charter images on [Hungaricana](https://archives.hungaricana.hu/en/charters/).

All counts describe surviving, edited charters, not past events.

## Editions used
- *Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae*, vols. VIII–XVIII (4,807 charters). For 95 of them,
  37 in Vol. XVI and 56 in Vol. XVIII, it prints only a summary and the source, without the text. The pages with three more
  (XVIII/74–76) and the end of XVIII/73 are missing from the digital copy used.
- Where a newer edition prints a charter again, its text replaces the CDC's. This is so for 68 charters
  (`data/manual/editions.csv`): Porčić 2017 (42), Popić and Bećir 2022 (13) and 2023 (2), Halász and Miljan 2014
  (7), Lučić 1977 (2), Jakubovich and Pais 1929 (2). Each charter page lists the editions used.

## How far to trust it

- Words the OCR readings disagree on are flagged and highlighted on the charter pages. A word
  without a flag is not proven right. See [docs/review.md](docs/review.md).
- Strongly doubted words have mostly been read against the scan, by the assistant and not by a
  person. Weaker doubts are still open.
- Cyrillic and Glagolitic passages are not reliable. The charters that have them are marked.
- The edition's dates are checked where possible. Corrected and doubtful dates are marked, with the
  reason, and the date line stays as printed.
- Positions of places are unreviewed.

## AI models used

The work is done with [Claude Code](https://claude.com/claude-code) (Anthropic), directed by the project's owner. What the models
wrote has not been reviewed by a person.

| Work | Model |
|---|---|
| Main sessions: scripts, checks, dates, places, corrections, website | Claude Opus 5.5 until 24 December 2026, Claude Opus 5.6 since |
| Reading the charters: summaries in English and Croatian, places, issuer and act (Vol. X on) | Claude Sonnet 5.5 |
| Reading doubtful words on the scan; blind second reading of a sample | Claude Opus 5.5 to Vol. XIII, Claude Opus 5.6 from Vol. XIV |
| Looking up library records | Claude Haiku 5.5 |

The text itself was read by OCR (the scans' own text layer and Tesseract), which is not one of these models. Counted from the session logs on
the computer where the work is done, which begin on 8 December 2026; for the work before that (most of Vols. VIII and IX) only
the commits name a model, Claude Sonnet 5.5, and on later days they disagree with the logs:

<!-- models:start -->
| Model | Work | First – last day | Replies |
|---|---|---|---|
| Claude Opus 5.5 | main sessions | 2026-12-08 – 2026-12-24 | 10,081 |
| Claude Opus 5.6 | main sessions | 2026-12-24 – 2026-12-27 | 1,574 |
| Claude Opus 5.5 | other agents | 2026-12-08 – 2026-12-24 | 1,743 |
| Claude Haiku 5.5 | other agents | 2026-12-24 – 2026-12-26 | 11 |
| Claude Opus 5.6 | other agents | 2026-12-24 – 2026-12-26 | 542 |
| Claude Sonnet 5.5 | reading the charters (`charter-reader`) | 2026-12-08 – 2026-12-26 | 676 |
<!-- models:end -->

The table is written by `python pipeline/models_used.py`, from `data/manual/models_used.csv`.

## Build the website

Building from the files in this repository needs only Python 3:

```
python pipeline/02_build_db.py
python web/build_web.py
python -m http.server 8765 --bind 127.0.0.1 --directory web/site
```

Then open http://127.0.0.1:8765.

## Process a volume from its scan

This also needs [PyMuPDF](https://pymupdf.readthedocs.io/), Tesseract with the `hrv`, `eng` and
`lat` models in `tools/tessdata`, and the volume's PDF in `sources/primary/`.

```
python pipeline/01_split.py 9 sources/primary/cdc_vol09_1321-1331.pdf
python pipeline/ocr_correct.py 9 sources/primary/cdc_vol09_1321-1331.pdf
python pipeline/flag_uncertain.py 9 sources/primary/cdc_vol09_1321-1331.pdf
python pipeline/build.py --no-web
python pipeline/ocr_check.py 9 sources/primary/cdc_vol09_1321-1331.pdf
python pipeline/text_checks.py --volume 9
```

`build.py` builds the database, checks the dates and validates the result; without `--no-web` it also
builds the website. These commands are only the automatic part: doubtful words are then read on the
scan and corrections recorded in `data/manual/`. The scripts handle only the *Codex diplomaticus* so
far. Known problems of the scans and the edition are in [docs/review.md](docs/review.md) and in each
volume's file in [docs/volumes](docs/volumes); the working rules are in [CLAUDE.md](CLAUDE.md).

## Layout

| Folder | Contents |
|---|---|
| `data/documents/` | one JSONL file per volume, generated by the splitter; do not edit by hand |
| `data/manual/` | corrections, dates, places, summaries, literature, links between charters and prices |
| `data/review/` | OCR comparisons, flags and date checks |
| `pipeline/` | splitting, OCR checks, database build, validation, place names, literature search |
| `web/` | page sources and the site builder |
| `docs/` | [architecture](docs/architecture.md) (the first plan), [diary](docs/diary.md), [review](docs/review.md), [volumes](docs/volumes) (state of each volume), [roadmap](docs/roadmap.md) |

Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## Sources and rights

- **Edition:** scans from the [HAZU digital collection](https://dizbi.hazu.hr/?pr=i&id=196996).
  The scans and the secondary literature are not part of this repository. The library marks Vols. VIII–XV as public domain
  and Vol. XVI (1976) as in copyright. Each charter page shows the marking and names the volume's editors.
- **Literature:** works used are listed in `data/manual/literature.csv` and cited on the pages that
  use them.
- **Charter images:** only links are stored. Republishing the images needs the permission of the
  National Archives of Hungary.
- **Base map:** Natural Earth and AWS Terrain Tiles.
- **Engel's atlas of medieval Hungary (Engel2021, BTK):** used to identify places, with a reference on
  the charter pages. Its original data files are not part of this repository.

## License

[GNU General Public License v3](LICENSE).
