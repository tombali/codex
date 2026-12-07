# Changelog

Newest first.

## 2026-12-07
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
