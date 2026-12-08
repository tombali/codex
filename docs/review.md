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

## Translations checked against published ones (2026-12-08)
Compared 8 of 949: seven Croatian translations in N. Klaić (1972) and one Latin regest in
Halász–Miljan (2014). No full translations were found online.
- Agree: VIII/24, VIII/119, VIII/246, IX/320, IX/346.
- The editor's own summary is vague or wrong, and the English follows it: VIII/72, IX/206, IX/421.
  Doubt notes added. Checking English against Croatian cannot find such errors.
- VIII/24: Klaić reads the place of issue Hotuča where the edition has Hocucha (for the place work).
- IX/346: Klaić resolves St Gall's day as 14 October; the feast is 16 October, as we have it.
- Klaić writes ban Mikac where the editor's summaries have Mikić (for name normalisation).
- IX/256: the original's year was not legible to me on the image; the date rests on the archive
  catalogue and Halász–Miljan. Its text has not been compared with the printed copy.

## Texts taken from newer editions (2026-12-08)
- IX/421 (Halász–Miljan 2014), VIII/448 and VIII/324 (Popić–Bećir 2023). Texts copied from the PDF
  files and compared by program with an OCR reading of the pages (IX/421 343 of 349 words, VIII/448
  all 417, VIII/324 1569 of 1582; the rest are OCR slips). Not proofread by a person.
- **IX/421 year:** 1330 in both editions, 1321 in the archive catalogue (DF 230370). Open.
- VIII/448 and VIII/324 rest on Lučić's copies; the article's holding code HR-NAS is read as the Split
  archdiocesan archive (not stated in words in the article).
- **Rights:** the Diplomatarium reserves all rights. Check that the newer texts may be reproduced
  before the site is published or the files are pushed to a public repository.
- Not held locally and possibly re-editing our charters: M. Barada, *Trogirski spomenici*;
  Popić–Bećir, *Acta et reformationes*.
- The CDC volumes' other searches covered only books in `sources/secondary/` whose text could be
  read or that name volumes VIII and IX; image-only books were not searched, apart from Šišić (1912),
  which holds documents of 1507–1512.

## Accuracy sample (2026-12-08)
`data/review/sample_01.csv`: 50 random charters, 441 claims, for a person to judge (right, wrong,
unsure). `python pipeline/sample.py --score` gives the error rates. Not yet filled in. The user will not judge it by hand; see
the second reading below.

### Blind second reading (2026-12-08)
A second AI reader got only the Latin and the source notes of the 50 charters (instructed to open
nothing else). This is agreement between two machine readings, **not** measured accuracy.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 43 | 0 | 7 |
| issuer | 46 | 4 | 0 |
| action | 38 | 12 | 0 |
| form | 49 | 1 | 0 |
| text rests on | 48 | 1 | 1 |
| archive | 49 | 1 | 0 |
| prices | 7 charters | 1 | 0 |

Settled against the text: 3 issuers, 6 actions, 1 form, 1 archive, 1 missed pledge, 2 places of
writing, 14 English summaries (mostly following a wrong or empty summary of the editor), one new
doubtful date (VIII/239). Kept as they were: judgement calls on VIII/63, VIII/239, VIII/341,
VIII/447, IX/87, IX/102 and IX/333.

**Open**
- The Croatian pages still show the editor's summary, including the wrong ones (VIII/194, VIII/427,
  IX/8, IX/19, IX/98, IX/102, IX/282, IX/380); the correction is noted only on the English page.
- The other 899 English summaries follow the editor's and have not been compared with the Latin.
- VIII/28 at Vienna (not Vienne) is a project conclusion from the legate's own words; check it
  against literature on his legation.
- VIII/427: the printed gaps (dots) are missing from our text.

## Places identified (2026-12-08, project conclusions, unreviewed)
- Places of writing: 31 more charters mapped (`issue_place_ids.csv`), the doubtful ones flagged;
  21 stay unmapped (several places in one date line, sites not located, or Ramoci on Cyprus).
- IX/321: *in civitate Austrie* is Cividale; the editor's date line reads it as "the state of Austria".
- Named places: 39 more mentions identified, most marked doubtful as name matches; 223 stay
  unidentified, many of them field and vineyard names.
- Coordinates from OpenStreetMap; no Engel data used. Identifications were not checked against the
  topographic literature in `sources/secondary/`.

## People, pilot (2026-12-08, machine reading, unreviewed)
- `persons.csv`, `person_mentions.csv`: the 50 sample charters, 332 mentions of 283 people, each with
  the Latin words. 25 people occur in more than one charter, joined only where office and date agree.
- Left out: neighbours named in boundaries; people without a name; VIII/18 (Cyrillic). VIII/126 and
  VIII/341 name nobody.

## Summaries written from the charter texts (2026-12-08)
- 949 charters, English then Croatian, machine, unreviewed. 946 written by 11 agents from the texts;
  3 follow the newer editions' own summaries. 280 carry a doubt; 160 of those notes
  mention the editor.
- Checked here: all present and tied to the current text; sale and pledge sums against `prices.csv`;
  12 short charters read against the Latin; six known errors of the editor came out right. The other
  summaries have not been read against the Latin a second time.
- VIII/16 prints no text: its summary rests on the editor.
- Issuer and type of act were reviewed against these summaries afterwards (below).

**Faults in the splitting found by the writers (fixed 2026-12-08)**
- End of the charter text moved back from the source note: VIII/56, 116, 136, 299, 362; IX/20, 57,
  119, 276, 291, 347, 394. VIII/277's long note is as the book prints it.
- Footnotes put under their own charter: VIII/317, VIII/343 (checked on the page). Footnote taken out
  of the text: VIII/375. A repeated search for such endings and openings is clean.
- Q read for Ç, corrected on the scan: VIII/3, 187, 284; IX/128 (IX/78 really prints Q).
- VIII/215 and VIII/434 are printed as we have them. VIII/422 reads Vasvár (the editor's Pécs is wrong).
- Not looked at: the footnotes with a run of Latin that `validate.py` lists for VIII/325 and VIII/452.

**Issuer and type of act (2026-12-08)**
- All 949 read as issuer, act, Latin opening and our summary; changed: type of act 62, issuer 18
  (`classification_overrides.csv`, method `machine`). Only clear errors; borderline cases were left.
- The full Latin was not reread for this. Form (new / confirmation / transcript) was not reviewed.
- Priced charters not filed as sales: IX/216, 237, 434 (acknowledgements of debt for goods bought).
- Places named were then read from the Latin (below).

## Places named, read from the charter texts (2026-12-08, machine, unreviewed)
- All 949 charters read by 11 agents: 2034 names in 837 charters (before: 545, from the editor's
  summaries); 1077 are on the map, 957 are not identified, 269 are marked doubtful.
- 57 names are still quoted from the editor's summary because the printed text does not show them
  (often an inserted older charter that is not repeated). 4 listed names dropped as mistaken: VIII/106
  Topusko, VIII/230 Szeged, IX/405 Mihaljevac, IX/429 Lika.
- Checked here: every quotation is in its text; 30 random names read in context, no wrong place seen.
  There was no second reading, so completeness is not known.
- Linked by modern name alone to places already in the gazetteer: 757, mostly towns. A shared name
  could still mislead.
- Then 100 places were added to `places.csv` and 183 more names linked: 1,260 of 2,034 are on the map.
  Coordinates from OpenStreetMap, regions and a few sites entered by hand, Zamlača from populus.
  Doubtful matches were compared with Engel (local only; none of his data or coordinates is used in the
  files) and the populus place list; those only name matches stay marked doubtful.
- Left off the map: rivers, Podgorje (IX/296), Ratac, Župa dubrovačka; field and vineyard names.
- IX/99 *Arpatorlo* moved from Opatovac to Ruma. IX/8 *Bela* kept near Ivanec, doubtful. IX/235
  Obrovac unlinked (a site by Zadar).
- Far places (for example Alexandria, Methoni) may lie outside the drawn base map; not checked.
- IX/449 *Polensem* corrected on the scan. VIII/86 is printed as an excerpt; IX/170 *eiusdin* is as printed.

## Identifications after Engel (2026-12-08, project conclusions, unreviewed)
- Unmapped names matched by spelling against Engel (Slavonian counties) and the populus list: 103
  candidates, 37 names linked where county and context fit; most marked doubtful. Zadar field names that
  only happen to match Slavonian villages were rejected.
- Coordinates are from populus or OpenStreetMap (Engel has none).
- Lipa (VIII/301) and Dedići (IX/343) found no coordinates and stay unmapped.
- The `engel2021` citation wording was written here: check it against the form BTK asks for.

## Hits of the new text checks, not yet read (2026-12-08)
`pipeline/text_checks.py` on VIII and IX; nothing was changed.
- Editor's remarks without brackets or perhaps misplaced: VIII/161, VIII/442, IX/2, IX/90, IX/210.
- Capital Q perhaps for Ç: VIII/179, VIII/335, IX/78, IX/176.
- 19 texts ending without a full stop (`--show unfinished`); 20 with Croatian letters, partly summaries
  standing where there is no Latin (`--show diacritics`).

## VIII/27 and VIII/28, Niccolò of Ostia (2026-12-08)
- "Datum Vienne" = Vienna for both: Skorka 2013, note 26, has the legate dating from Vienna from July 1302
  (Anjou-kori oklevéltár I, no. 250). Applying it to these two is the project's conclusion.
- Read: Miloš Marek, Slovak Studies 1–2/2016, p. 20, has VIII/27's grant made in Vienna on 18 July 1302
  (Anjou-kori oklevéltár I, p. 150, no. 250). VIII/28 is not mentioned there.
- VIII/27 prints "Bonifacii pape VIIII" (checked on the scan); Boniface VIII is meant, as in VIII/28.
