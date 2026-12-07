# Changelog

Newest first.

## 2026-12-07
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
