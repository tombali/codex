# Work diary

Oldest first. One entry per working session: **Done / Decided / Open**.

## 2026-12-07 - Design and Vol. VIII pilot

**Done**
- Compared with `populus-early-modern-croatia` and wrote the design (`architecture.md`).
- Looked at Engel2021: `Desktop\engel.csv` has 24,218 settlements, no coordinates, and no `ő`/`ű`.
- Found all 18 CDC volumes in HAZU DiZbi (14 public domain, 4 in copyright).
- Downloaded Vol. VIII (1301-1320, 682 PDF pages, 50.8 MB) to `sources/primary`.
- The PDF already has a text layer, so no new OCR was run.
- Split the volume into 474 documents (numbers 1-475) by typography.
- Built `db/codex.sqlite`: 328 of 392 printed places of issue linked, 38 DL numbers found.
- Checked against the volume's Latin Summarium: 426 of 441 matched documents have the same year.

**Decided**
- Public website; translations in English and Croatian.
- SQLite, rebuilt from text files in git.
- Translation waits for the user's books and dictionaries in `sources/secondary`.

**Open**
- Number 152 is missing (probably merged into a neighbour).
- No date line recognised for some documents (e.g. 4, 80, 274, 292); no year for 5.
- No. 272 reads 1318, the Summarium says 1313 (likely OCR). No. 366: 1317 against 1316, unchecked.
- Check 139, 190, 216, 232, 282 for a second heading inside.
- Some Summarium mismatches (464-474) are OCR errors in the Summarium itself.
- OCR quality: Latin is good but has errors (*films* for *filius*); names in the italic Croatian
  summaries can be garbled (no. 10). Decide on re-OCR before publishing texts.
- Short notices (e.g. no. 9) put some italic text in the summary field instead of the text.
- Accuracy has not been measured on a hand-checked sample; only one page was compared with the scan.
- Place coordinates in `data/manual/issue_places.csv` were typed by the assistant; review them.
- Ask BTK about Engel geometry and permission to publish.
- Not started: Engel import, people and places mentioned in texts, translations, website.

## 2026-12-07 (later) - OCR check

**Done**
- Ran Tesseract (hrv+eng) on Vol. VIII and compared it with the PDF's text layer:
  182,482 words, 6.0% disputed. Latin text 4.5%, date lines 4.0%, source notes 19.2%,
  Croatian summaries 23.0%. 66 documents are over 10%. 305 places have Cyrillic or Greek letters.
- Sampled disagreements: in Latin, Tesseract is often right (*filius*, *tam*, *quem*, *Svinicu*);
  in italic Croatian it is often worse than the PDF text.

**Decided**
- Text quality is always checked with OCR.

**Open**
- No text has been corrected yet. A disagreement is a candidate error, not a proven one,
  and words both readings get wrong are not detected.
- A Tesseract Latin model (`lat`) would probably help; downloading it needs the user's OK.

## 2026-12-07 (later) - Text corrections

**Done**
- With the user's OK, downloaded the Latin Tesseract model (`tessdata_best`, 9.7 MB).
- Applied 2,176 corrections in about 400 documents (2,175 by rule, 1 checked on the scan).
- Compared samples with the page scans. The first sample showed that real Cyrillic was being
  turned into Latin gibberish and the editor's "(!)" was mangled; a later one showed a word split
  across lines being duplicated. The rules were tightened each time, before anything was applied.
- Final rules: a random sample of 56 matched the scan 56 of 56; the riskiest cases also checked
  were right apart from the split-word fault, which was then fixed.

**Open**
- Errors remain, e.g. 8 documents still contain "nee" and 7 "tarn"; names are not corrected.
- Croatian summaries and source notes had very few corrections (they are the weakest text).
- Charters in Cyrillic (nos. 18, 22, 66, 78, 79, 90, 284, 439, 469) have unreliable text and
  need a separate Cyrillic / Church Slavonic OCR.
- Overall accuracy of the corrected text has still not been measured against a hand transcription.

## 2026-12-07 (later) - Tracking uncertain text

**Done**
- Flagged doubtful and unconfirmed items: 8,296 high, 4,550 low, including 83 doubts about
  whole documents (in 60 charters). Tested a decision round trip, then removed the test rows.

**Decided**
- Anything unsure or unconfirmed is flagged and tracked, in this and later steps.

**Open**
- All flags are open; nothing has been reviewed by a person.
- Footnotes are not compared or flagged yet.
- Place-of-issue coordinates are marked `unreviewed` in `place`, not in `text_flag`.
- A review screen showing the scan next to each flag would make this practical.

## 2026-12-07 (later) - Maps, charts and charter pages

**Done**
- Built the local site on the populus map approach (SVG, no map library), with a core and a
  Europe view, year slider, filters, charts, search with CSV export and a page per charter.
- Checked 7 doubtful dates on the scans (no. 272 is 1313, not 1318). 375 of 474 charters mapped.
- Used Engel: map layer and notes on places of issue. Coordinates borrowed from populus by
  modern name (434 by name, 199 "near").
- Checked in Chrome: both views, slider, filters, charter pages 10, 18, 475, dark and light,
  420 px width. Tile totals match database queries. The public build holds no Engel data.

**Decided**
- Translations on hold. Other visualisation ideas are kept in `roadmap.md`.
- Engel is used locally; publishing it still needs BTK permission.

**Open**
- Issuer is unclassified for 219 charters and action for 242; none of the categories is reviewed.
- Place coordinates are unreviewed; 99 charters have no mapped place.
- Engel layer covers mainly the Križevci and Zagreb area (where populus has coordinates).
- No. 80 has no summary or text (lost in splitting). No. 152 is still missing.
- Compared no. 475 with the scan: the highlights caught real misreadings ("2d." for 24, "617" for
  647), but words split in two ("fer e" for fere, "ali qua" for aliqua) are not marked. The OCR
  flagging needs a check for split words.
- Not published, not committed.

## 2026-12-07 - Volume gaps logged

**Done**
- Logged nos. 80 and 152 under "Known gaps to fix" in `review.md`.

**Decided**
- To be fixed later.

**Open**
- Vol. VIII: no. 80 has no summary or text; no. 152 is missing.

## 2026-12-07 - Engel taken off the website

**Done**
- Removed the Engel map layer, the Engel notes on places of issue, the local-build warning and
  the `--public` flag. `pipeline/engel.py` still loads the data into the local database.

**Decided**
- Engel will be used, but not for these visualisations.

**Open**
- What Engel will be used for.

## 2026-12-07 - Places mentioned, comparison maps, boundary walk

**Done**
- Read all 474 summaries and listed 249 place mentions in 172 charters; 134 are placed.
- Map switch (written at / property / origin), Compare page (by period or issuer), walk
  diagram for no. 10, places named on charter pages.
- Checked three misread names on the scans.

**Decided**
- Mentions have two roles, property and origin. Titles, towns acting as parties, travel
  destinations and indulgences are not counted.

**Open**
- 115 mentions are not identified; no position or identification is reviewed.
- Only the summaries are used, not the Latin texts.
- Walks exist for one charter only.

## 2026-12-07 - Croatian and English, theme choice

**Done**
- Header switches for theme and language, remembered in the browser; `?lang=` overrides.
- Translated the interface, categories, place names and boundary walk into both languages.
- Machine-translated 467 editor's summaries into English; 39 carry a doubt.
- Checked unclear summaries on the scans; sampled 30 translations.

**Decided**
- Summaries are translated; Latin texts, date lines, source notes and names as printed are not.

**Open**
- No translation or Croatian interface text has been reviewed by a person.
- Seven charters have no summary; some summaries break off (see `review.md`).
- Translation of the Latin texts is still on hold.

## 2026-12-07 - Five more boundary walks

**Done**
- Walks for nos. 106, 135, 210, 267, 327, in both languages; six charters have one now.

**Decided**
- Charters whose description returns to its starting mark were chosen.

**Open**
- All headings not stated in the Latin, the line lengths and the tree readings are unreviewed.
- No. 314 describes two separate boundaries; the diagram cannot show that yet.
- No. 210 has a footnote inside its Latin text.

