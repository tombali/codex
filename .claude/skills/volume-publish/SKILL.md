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
- Look at the pages in the browser (HR and EN) only if website code or its data shape changed.
- Update `docs/review.md`, `docs/diary.md`, `CHANGELOG.md`. Commit or push only when asked.
- Croatian counted nouns take three forms (1 marka, 2–4 marke, 5 maraka; 21 marka): use `count()`
  with `NOUNS` in `web/js/i18n.js`, never a fixed word after a number.
- `build_web.py` reads one interface string per line.
`web/fetch_geo.py` and `web/fetch_terrain.py` rebuild the base map (only when its extent changes).

## When done
Write the result and what is still open under "Publication" in the book's file in `docs/volumes/`, so the next stage can
start in a fresh session. Tell the user to start it with `/clear`.
