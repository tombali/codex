# Reviewing uncertain text

Every doubtful or only machine-confirmed item is listed in `data/review/uncertain_volNN.csv`
and loaded into the `text_flag` table. That file is regenerated; **do not edit it**.

- `level = high`: neither OCR reading supports the word, it has foreign letters, or the whole
  document is in doubt.
- `level = low`: one of two readings disagrees, or a rule corrected it and nobody has confirmed it.
- A word without a flag is *not* proven right. All readings can share the same error.

## Recording a decision
Add a row to `data/manual/review_decisions.csv`, then run `python pipeline/02_build_db.py`.

| Column | Value |
|---|---|
| `id`, `field`, `position` | copy from the flag |
| `reason` | needed only for `field = document` (copy it, leave `position` empty) |
| `decision` | `confirmed` (current text is right), `fixed`, or `unreadable` |
| `new` | the right word, only for `fixed` |
| `note` | anything worth remembering |

To undo a wrong rule correction, use `fixed` and put the raw word in `new`.

## Useful queries
```sql
-- worst documents first
SELECT * FROM v_document_quality ORDER BY open_high DESC;
-- everything open in one charter, with the page to look at
SELECT * FROM text_flag WHERE document_id = 'cdc-08-0010' AND status = 'open';
```

## Passages filed wrongly
The gaps logged earlier on 2026-12-07 (nos. 4, 28, 80, 152, 160, 161, 210, 274, 292, 469 and the
broken summaries) are fixed in `data/manual/field_moves.csv` (move or drop a passage) and
`field_text.csv` (transcribed from the page).

## Places mentioned and boundary walks
- `data/manual/place_mentions.csv`: listed by hand from the Croatian summaries. `certainty` is
  `unreviewed` or `doubtful`; an empty `place_id` means the name is not identified. To review one,
  correct the row and set `confirmed`.
- `data/manual/places.csv`: positions, none reviewed. `area` marks counties, islands and the like.
- `data/manual/boundary_walks.csv`: nos. 10, 106, 135, 210, 267, 327. English landmark names are machine-made; several
  tree names are readings of mine (`note` column).
- `pipeline/validate.py` reports any quotation no longer found in the text.
- What counts: land, houses and estates concerned (`property`); people and merchants described by
  where they come from (`origin`). Not town governments, church titles or family surnames.
- Vol. IX (2026-12-08): listed from the summaries; 18 doubtful. Walks for nos. 4, 256 (first parcel),
  294, 316 (Chychan only) and 457. In no. 294 one leg is drawn west although the text says north.
  Tree and terrain words marked "our reading" have no cited source.
- Leads not followed: *otok sv. Mihalja* (left unlocated; perhaps Ugljan); *Veliki otok* (read as Dugi
  otok, doubtful); the second parcel of no. 256 and the other four estates of no. 316.
- IX/119: the end of the editor's remark "(Slijedi listina od kralja / Bele od g. 1225.)" stands at the
  start of the source note.

## English summaries
`data/manual/summaries_en_vol08.csv`: machine translations of the editor's Croatian summaries,
all unreviewed. The `doubt` column becomes an open flag (field `translation_en`) and shows on the
charter page. To correct one, edit the row. `validate.py` lists rows whose Croatian has changed.

Usage kept consistent: ban = ban; župan = župan; županija = county; knez = count; kaptol = chapter;
glasonoša (of a court) = messenger of the court; libra = pound; marka = mark; gonjaj = gonjaj;
predij, predijalac = praedium, praedialist; kmet = serf; dužd = doge; patrijarha gradski =
patriarch of Grado; Mala braća = Friars Minor. Personal names keep their Croatian forms, except
popes and monarchs.

## Not covered yet
- Footnotes are not compared with a second reading.
- Place coordinates carry their own mark (`place.certainty`).

## Boundary walks: literature and places
- No. 267, hill *Lupoglau* = field name Vopoglav: **doubtful**, our own inference from the map in
  Tkalčec 2002, 19. Its position is read from that print, scale estimated. Check on a current 1:5000 sheet.
- No. 267, land *Pakay* = Paka: probable (name only). Stream *Chano* and the other marks: not located.
- No. 327, *mege* read as boundary strip: no dictionary entry found.
- Readings not covered by a cited source remain unreviewed.
- Dobronić 1952 (now in `sources/secondary/boundaries/`): the places of the six walks were not found in it
  (searched by name in its text layer), so it is not cited. It covers the Zagreb Chapter's estates; use it for those.
- Possible leads not yet followed: no. 10 Svinica (two villages of that name); no. 210 Peklen/Paklenica.

## Words checked on the page images (2026-12-07)

`pipeline/scan_check.py` cuts each doubtful word out of the scan and records the reading in
`ocr_corrections_vol08.csv` with rule `checked_on_scan`. Such a word is no longer flagged.
It was read by the assistant, not proofread by a person.

Checked: visibly broken words and all high-level word flags outside the Cyrillic charters
(`--all-high` adds the common words).

Still open:
- A few dozen strong flags outside the Cyrillic charters.
- All low-level flags (about 4,500), which include the automatic corrections.
- The nine Cyrillic charters (about 1,580 flags).
- Words that could not be read or placed, e.g. no. 100 "Htusovu" (damaged print),
  no. 52 "odlučuje" (print looks like "adlučuje"), nos. 197 and 286.

Some review decisions now report "did not match a flag": the word was since checked on the scan.

### Vol. IX (2026-12-08)
Visibly broken words and high-level word flags outside the non-Latin charters were read the same
way (`ocr_corrections_vol09.csv`). Still open: about 50 words in Latin texts and 1 in a source note;
all low-level flags; the eight charters in `data/manual/non_latin.csv` (nos. 124, 177, 217, 231,
236, 249, 363, 471). The Latin parts of nos. 217, 236, 249 and 363 are not checked.

## Dates
`pipeline/check_dates.py` writes `data/review/dates_volNN.csv`. Every `differs` is flagged until a row
in `data/manual/date_checks.csv` settles it (`corrected`, `confirmed` or `doubtful`). A corrected
value goes in `document_overrides.csv`. Verdict `not_read` means the date is unchecked.

Where the program cannot read a clause, the result of reading the text by hand goes in
`data/manual/dates_read.csv` and shows as `by_hand_*`. On 2026-12-08, 175 charters: 79 agree,
10 agree in day (no year in the clause), 6 in year or month only,
9 are Cyrillic, and 71 have no date of their own in the printed text.

**Those 71 dates rest on the edition alone** and still need an outside source:
- VIII: 1, 9, 12, 16, 19, 36, 40, 44, 49, 53, 56, 58, 63, 80, 96, 101, 116, 129, 136, 137, 146, 147, 149, 150, 151, 156, 164, 166, 167, 173, 174, 199, 200, 201, 202, 215, 288, 329, 333, 337, 338, 341, 344, 352, 363, 365, 371, 382, 420, 428, 448
- IX: 5, 20, 41, 55, 57, 62, 87, 112, 151, 189, 195, 240, 263, 276, 291, 329, 364, 409, 437, 474

## Charter images
`data/manual/charter_images.csv`: `charter` = record of the cited DL number with the same date;
`source` = later document carrying the text; `probable` = not certain. Set `checked` after comparing
the image. Not yet searched: charters without a DL number.

## For later: Cyrillic charters
Nos. 18, 22, 66, 78, 79, 90, 284, 439, 469. Need Cyrillic OCR or a person who reads them.

## Issuer and action categories (2026-12-08)
Issuer and one main act per charter, in `data/manual/classification_overrides.csv`, all `machine` and unreviewed.
To correct one, change the value and clear `method`: it then counts as confirmed.
Borderline groups worth a look: orders against grants in papal letters, "letter, report or note",
land given for planting vines (counted as lease).

## Links and prices (2026-12-08)
`data/manual/charter_links.csv` (`certainty`) and `data/manual/prices.csv` (`certainty`, `quote`).
All are unreviewed; rows marked `doubtful` say why in the note.

Cited dates checked on 2026-12-08:
- Settled, the editor's remark or summary is wrong: VIII/376 (26 May 1268, read on the manuscript),
  VIII/385 (1311), IX/126 (31 October 1313), IX/137 (12 December 1323).
- **Open:** VIII/396, the ban's charter confirmed (10 or 23 June 1313): the edition omits its text;
  the Liber privilegiorum or Tkalčić's Monumenta would show it.
- **Open:** King Stephen's privilege confirmed in IX/66 (19 July, 29 July or 29 June 1270): CDC
  vol. V, p. 552-553, or the Šibenski diplomatarij (1986) would show it.
IX/384 prints 1825 in a remark.
IX/119: an editor's remark is split between the text and the source note.

Left out of the prices: VIII/67 (sum illegible), VIII/298 and IX/397 (money alongside an exchange),
VIII/466 and IX/437 (tax farm, rent), IX/177 (Cyrillic). Repeats of the Zrin pledge (IX/343, 353)
are counted once. Marks of different kinds are charted together.
