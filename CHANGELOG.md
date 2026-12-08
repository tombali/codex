# Changelog

Newest first.

## 2026-12-08
- Skill `volume-search` and `pipeline/searches.py`: every charter checked on five sites, logged.
  VIII/27 and /28 cite Marek 2016 (VIII/27 named there as written in Vienna).
- VIII/27 place of writing: Vienna, not Vienne, as for its twin VIII/28. Both now cite Skorka 2013
  (`skorka2013`) and are no longer marked doubtful.
- `/new-volume` takes a PDF file name; books other than CDC are surveyed before anything is run.
- Tools `build`, `show`, `manual`, `page`, `text_checks`, `gazetteer`, `reading`, `batches` in `pipeline/`.
  Volume instructions moved from `CLAUDE.md` into six skills; `charter-reader` agent (Sonnet). No data changed.
- Engel used (permission confirmed): 37 more names mapped, 20 places added; `engel2021` cited on 47
  charters. Rules updated; original CSV files stay uncommitted.
- 100 places added; 1,260 of 2,034 named places mapped. IX/99 moved to Ruma.
- The three texts from newer editions are in the repository, with their references (permission
  confirmed by the user).
- Places named now come from the charter texts: 2034 names (1077 mapped), up from 545. New
  `pipeline/mentions.py` and `docs/place_mentions.md`; `place_mention` has a `source` column; page
  wording updated in both languages. IX/449 reading corrected.
- Issuer (18) and type of act (62) corrected after reading all charters against the new summaries.
- Splitting faults fixed: text ends recovered from source notes (12 charters), footnotes moved (3),
  Q for Ç corrected (4); affected summaries updated. `at=join` now works across fields.
- Summaries of all 949 charters rewritten from the charter texts, in English and Croatian (new
  `summaries_vol08/09.csv`, `pipeline/summaries.py`, `docs/summaries.md`; old `summaries_en_*` removed).
  The site shows them, with the editor's printed summary underneath.
- VIII/266 redated to 6 November 1312; VIII/320 and IX/435 marked doubtful.
- New `pipeline/second_reading.py` and `docs/second_reading.md`; the blind second reading is now a
  rule in CLAUDE.md.
- Blind second reading of the 50 sample charters: 14 English summaries, 11 categories, one pledge, two
  places of writing corrected; VIII/239 marked doubtful. Wider faults fixed: 12 date lines whose place
  was not read; 14 sources wrongly labelled "from a printed work".
- Places: 31 more places of writing and 39 more named places mapped (39 new places);
  new `issue_place_ids.csv`.
- New `pipeline/sample.py` and `data/review/sample_01.csv` (accuracy sample of 50 charters).
- People pilot: `persons.csv`, `person_mentions.csv`, tables `person`, `person_mention`; quotations
  checked by `validate.py`. Not shown on the website.
- Newer editions replace the CDC text: IX/421 (Halász–Miljan 2014), VIII/448 and VIII/324 (Popić–Bećir
  2023); VIII/448 redated to 1 June 1315. New `editions.csv`, `edition_texts/`, table `edition_text`;
  charter pages and charts list the editions used. IX/421's year flagged (archive says 1321).
- Categories: new "form" (new act, confirmation, transcript); 99 confirmations and transcripts given
  their underlying act; "original or copy" became what the printed text rests on (unknown 394 to 2);
  more archives recognised (unknown 409 to 175); six double printings counted once in maps and charts.
- IX/256 redated to 1 October 1324 (original DL 38712). Eight English summaries checked against
  published translations; doubt notes on VIII/72, IX/206, IX/421; Klaić (1972) cited.
- Website: connections map (place of writing to places concerned), chart of how far back
  confirmations and transcripts reach, grids of issuer, action and year, and the chain of linked
  charters on charter pages.
- Lost text restored from the page: VIII/285 (most of the charter, with its price of 50 marks),
  IX/164 (end of the act) and the end of the source note of VIII/277. `validate.py` now looks for
  Latin caught in footnotes.
- Cited dates checked: four settled, IX/126 linked to VIII/285, IX/66 marked doubtful (cites Margetić).
- VIII/285 had no month or day (letter-spaced date line): now 31 October, at Buda.
- Issuer category redone from the summaries and the Latin openings (`machine`, unreviewed): new
  values "Private persons" and "County or court official"; unclassified down from 387 to 15.
- Action category fixed. The sale rule matched "biskupu" (kupu); the rules now match word starts.
  Every summary was read and given one of 15 categories (`classification_overrides.csv`, method
  `machine`), replacing 216 "sales" with 130 and 431 unclassified with none.
- Links between charters: 171 in `data/manual/charter_links.csv` (new table `charter_link`), shown on
  charter pages. Sale, auction and pledge sums: 141 in `data/manual/prices.csv` (new table `price`),
  shown on charter pages and in two new charts. `validate.py` checks both.
- Fourteen days the splitter had dropped or misread are corrected (IX/143 is 26 January, not 5).
- Vol. IX: 296 places mentioned in 204 charters (45 new places); boundary walks for nos. 4, 256,
  294, 316 and 457. A source note moved out of the text of no. 294.
- Engel: newer exports stored in `sources/secondary/engel/` (local only); `engel.py` reads them.
- Vol. VIII: footnotes still inside about 25 charter texts moved out; Vol. IX: eight more, and IX/248
  marked for Cyrillic. Eleven Latin words with specks read as diacritics fixed.
- Dates the program cannot read were read by hand (new `data/manual/dates_read.csv`, shown by
  `check_dates.py` as `by_hand_*`). IX/97 redated to 20 June 1323; IX/217 marked doubtful.
- Five date ranges now stored by their first day (VIII/168, 182; IX/201, 213, 472).
- CLAUDE.md: the checks every new volume gets.
- Roadmap: publishing put off; a server and database option added.
- Vol. IX: about 4,260 doubtful words read on the scan, about 2,590 of them corrected.
- Vol. IX: footnotes, notes on the back, printer's marks and page numbers still inside charter texts
  moved out (`field_moves.csv`).
- Vol. IX: eight charters with Cyrillic or Glagolitic marked unreliable (new
  `data/manual/non_latin.csv`, read by `flag_uncertain.py`; interface message updated).
- `scan_check.py` no longer puts words already read on new sheets.

## 2026-12-07
- README written: contents, how far to trust the text, build steps, sources and rights.
- VIII/426 redated from 29 March 1319 to 29 March 1413 (John XXIII; Popić and Bećir 2023). The
  comparison page gives a far-off year its own panel.
- Matijević (1937) added to the literature; its redatings concern Vols. IV and V.
- Volume IX added: 474 charters (1321-1332) with checked summaries, English machine summaries,
  15 corrected and 10 doubtful dates, 61 Hungaricana links, 18 places of issue.
- Vol. VIII: no. 361 redated to 1317; nos. 20, 124, 217, 339, 388 marked doubtful.
- `check_dates.py` checks indictions and more papal regnal years. Year styles from Stipišić (1991).
- Splitter handles a misread Summarium heading and several lost numbers in a row; new document flag
  `scan_page_cut_off`. Site shows volume and number and periods over the whole range.
- Dates checked against the charters' own dating clauses (new `pipeline/check_dates.py`). Six dates
  printed wrongly in the edition are corrected (nos. 121, 155, 163, 374, 411, 418); five are marked
  doubtful. New `data/manual/date_checks.csv`, table `date_check`; shown on the charter page.
- Links to Hungaricana images for 51 charters (new `data/manual/charter_images.csv`, table
  `charter_image`), shown on the charter page. Links only.
- No. 152 recovered (the splitter missed a bracketed date line); 475 charters.
- Footnotes, sheet marks, source notes and summaries filed in the wrong field are moved
  (`field_moves.csv`); lost passages of nos. 80, 452, 469, 470 transcribed (`field_text.csv`).
  Every charter now has a source note. English summaries now cover all 475.
- `validate.py` reads the edition's Summarium only in sequence. `DL` numbers parsed more widely (50).
- `CLAUDE.md`: rules on Hungaricana and on dates, and the problems to check in each new volume.
- Second pass over the page images: the strong doubts on common words (1,862 words, 533 changed).
  Strong flags fell from 3,518 to 1,665, nearly all in the Cyrillic charters.
- Place name in nos. 273, 367, 393, 462 is printed "Rači" (was read "Raci"); English "Rača".
- Dates fixed (`document_overrides.csv`): nos. 73 and 142 had no day; nos. 179, 197, 242, 268
  (date ranges) mixed the first year with the last day and month.
- Doubtful and broken-looking words of Vol. VIII read against the page images: about 5,000 checked,
  about 3,000 differ from the raw OCR (`ocr_corrections_vol08.csv`, rule `checked_on_scan`).
- New `pipeline/scan_check.py` (word cut-outs from the scan, and recording of readings).
- `02_build_db.py` keeps flag positions right when a correction splits or joins words.
- English summaries, place quotations and boundary-walk quotations updated to the corrected text.
- Boundary walks: readings revised from the literature (no. 135 *ilex* = Turkey oak, no. 10 *iula* = walnut).
- Literature cited on charter pages (`literature.csv`, `charter_literature.csv`).
- Tried no. 267 on a modern map, then removed it: walks stay as schemas. Points kept in `walk_points.csv`.
- Charter page split into tabs: Charter, Boundary walk (where there is one), Places, Details. Full page width.
- Added boundary walks for nos. 106, 135, 210, 267 and 327 (diagonal legs now supported).
- Website in Croatian and English (`web/js/i18n.js`) with a theme choice (auto, light, dark).
- Added 467 machine English summaries (`data/manual/summaries_en_vol08.csv`), Croatian place and
  landmark names; schema: `place.name_hr`, `boundary_step.landmark_hr`, `note_hr`.
- Fixed seven summary misreadings after checking the scans (nos. 2, 28, 98, 130, 264, 463, 475).
- Script and style links carry a version tag, so browsers load rebuilt files.
- Added places mentioned in the summaries (`data/manual/place_mentions.csv`, `places.csv`), a
  "Places" switch on the map, a Compare page and a boundary walk diagram for no. 10.
- Schema: `place_mention`, `boundary_step`, `place.precision`. `validate.py` checks quotations.
- Fixed three place names in summaries after checking the scans (nos. 106, 287, 364).
- Removed Engel data from the website (map layer, place notes, `--public` flag); it stays in the database.
- Added the website (`web/`): map, charts, charter search and charter pages, built into `web/site/`.
- Added base map scripts (Natural Earth, AWS Terrain Tiles), `web/geo.json`, `web/img/`.
- Added `pipeline/classify.py` (issuer, action, original/copy, archive, editions; all unreviewed).
- Added `pipeline/engel.py`: 4,431 Slavonian Engel settlements, 633 placed (local only).
- Added `data/manual/document_overrides.csv` (7 dates checked on the scans) and 22 more places.
- Schema: `classification` and `engel_settlement` tables.
- Added `docs/roadmap.md`.
- Added `pipeline/flag_uncertain.py`, `data/review/uncertain_vol08.csv` and `docs/review.md`.
- Schema: `text_flag` table and `v_document_quality` view.
- Added `data/manual/review_decisions.csv` for confirmed, fixed or unreadable items.
- Added `pipeline/ocr_correct.py` and `data/manual/ocr_corrections_vol08.csv` (2,176 corrections).
- `pipeline/02_build_db.py` applies accepted corrections; raw `data/documents/` is unchanged.
- Added the Tesseract `lat` model (tessdata_best) to `tools/tessdata/` (local only).
- Added `pipeline/ocr_check.py` and `data/review/ocr_vol08*.csv`: second-OCR comparison.
- `CLAUDE.md`: text quality is always checked with OCR.
- Added `pipeline/01_split.py`: splits a CDC volume into documents.
- Added `pipeline/02_build_db.py` and `db/schema.sql`: SQLite with full-text search.
- Added `pipeline/validate.py`: numbering, date order and Summarium checks.
- Added `data/documents/cdc_vol08.jsonl` (474 documents).
- Added `data/manual/issue_places.csv` (30 places of issue, unreviewed).
- Added `docs/architecture.md`, `docs/diary.md`, `CLAUDE.md`.
- `.gitignore`: ignore `sources/` and `db/*.sqlite`.
