---
name: volume-publish
description: Stage 5 of a volume: build the site, look at it, record the work, commit when asked.
---

# Stage 5: publication
```
python pipeline/build.py
python -m http.server 8765 --bind 127.0.0.1 --directory web/site
```
- `VOLUMES` in `pipeline/02_build_db.py` must hold the volume's rights as the library marks them and its editors as on the title page (en, hr).
- A charter the edition prints without text: `parser:no_text` set to `confirmed` in `review_decisions.csv`, else its page says »no text recognised«.
- **Look at a few pages in the browser for every volume** (user, 2026-12-25), HR and EN, also when no code changed: an ordinary charter, one with a corrected and one
  with a doubtful date, one of each odd kind the volume has (no text, missing pages, newer edition), and the list. Read the notes, not only the layout.
- `build.py` lists under PROBLEMS open flags the site has no wording for (`DOUBTS` in `web/js/charter.js`, `i18n.js`), flags still open on what is settled, and missing
  local data. Settle them. In `review_decisions.csv` a flag on a **word** is closed with `confirmed`; `fixed` replaces the word by the `new` column, so an empty one deletes it.
- Update `docs/review.md`, `docs/diary.md`, `CHANGELOG.md`. Commit or push only when asked.
- Croatian counted nouns take three forms (1 marka, 2–4 marke, 5 maraka; 21 marka): use `count()`
  with `NOUNS` in `web/js/i18n.js`, never a fixed word after a number.
- `build_web.py` reads one interface string per line.
`web/fetch_geo.py` and `web/fetch_terrain.py` rebuild the base map (only when its extent changes).

## When done
Write the result and what is still open under "Publication" in the book's file in `docs/volumes/`, so the next stage can
start in a fresh session. Tell the user to start it with `/clear`.
