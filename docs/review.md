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
- Prices in gold ducats (34 rows, Vol. X) have no chart; they show on the charter pages only.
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

### Vol. X (2026-12-08)
All strong word flags outside the non-Latin charters were read the same way (`ocr_corrections_vol10.csv`),
by ten agents, one batch of sheets each; 11 doubtful readings spot-checked by the assistant (10 right).
Still open:
- Unreadable on the scan (17): X/22 "&" (2), 34 "tanta4" (full stop or footnote ⁴), 76 "/}.", 152
  "jnnanes" (Iohannes?), 164 "bĕa/ti/.", 182 "Clisst.", 190 "racJcitus" (radicitus?), 265 "ammonti",
  "ettftque", "tui" (badly printed page), 266 "lueri" (fueri/tueri), 276 "intercidiBatum", 291 "Cbien*,",
  295 "oCGurrén*", 299 "ineříti" (incliti?), 447 "iustiPrije", 459 "suosnue" (suosue/suosque).
- 68 flagged words not found on the scan by the text layer, one to three each in 63 charters.
- All low-level flags (about 5,650); the eight charters in `non_latin.csv`.
- X/239: "vbi sunt arbores has et tul, deinde" is printed heavy with a line through it. Printing fault or
  the editor's mark: not known; the text keeps the words.
- **Footnotes filed with the wrong charter (all volumes, found 2026-12-08 in stage 2 of X).** Where a
  charter ends on the page where the next begins, the page's footnotes go to the next charter. X/5's note
  (found under X/6) was put back. 31 more texts carry a note mark but have no footnotes:
  VIII/30, 94, 178, 209, 243, 395, 404, 435; IX/26, 33, 138, 156, 228, 307, 422, 453, 473;
  X/35, 45, 69, 85, 101, 114, 146, 155, 170, 198, 202, 285, 419, 469. Some of the notes now with the
  following charter are theirs (IX/33 "Ima biti trecentesimo", IX/228 "Pogrešno, mjesto IX", X/101
  "Pred ovom riječi pisano »Olyueri«", now under X/102); others belong where they are (X/286). Not yet
  checked page by page.
- **PDF pages out of order:** printed pp. 157 and 158 of X are PDF pp. 169 and 168. The splitter now reads
  them in printed order (`SWAPPED_PAGES` in `01_split.py`); X/102–104 re-split and their 54 corrections
  carried over. Other volumes were not checked for swapped pages.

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

**Vol. X (2026-12-08).** `check_dates.py` now reads the 1330s and 1340s (trigesimo, XXXmo, XL,
quadragesimo), two-word regnal years, Benedict XII and Clement VI, and more Sundays. 20 of the edition's
dates corrected (`date_checks.csv`), four of them misprints (X/384 1346, 404 1349, 427 1241, 435
"31 April"); six more stored dates were OCR or splitter faults (X/58, 234, 290, 304, 362, 470).
Project conclusions among them: X/75 (1334, 18th year of John XXII), X/284 (14 April 1338, 4th year of
Benedict XII), X/371–373 (29 February 1340, the Roman leap-year count). 66 dates read by hand
(`dates_read.csv`).
- **Doubtful:** X/5 (the text says 1302; the edition and the notary's indictions point to 1332), X/410
  (21 or 22 October 1340).
- **X/87:** a Christmas-style year and the indiction point to 31 December 1332, but the charter carries
  acts of October and December 1333; kept at 1333.
- **Rest on the edition alone (24):** X/34, 35, 36, 94, 118, 122–128, 130, 151, 175, 182, 194, 199, 231,
  374, 396, 419, 437, 461. Not read: the Cyrillic X/29, 44, 108, 174, 204, 222. X/225: year lost in the
  damaged opening.

## Charter images
`data/manual/charter_images.csv`: `charter` = record of the cited DL number with the same date;
`source` = later document carrying the text; `probable` = not certain. Set `checked` after comparing
the image. Not yet searched: charters without a DL number.
Vol. X (2026-12-08): 55 charters with a DL number looked up in the browser, seven searches; 50 linked (53 rows).
Not matched: X/470 (DL 852 holds 13th-century charters: misprint?), X/236, 239, 241, 242 (the edition
puts the transcript of 18 April 1337 under DL 33583, the archive has X/238 there). Catalogue dates that
differ: X/27, 146, 155 (the text supports the edition), X/405 (the archive is right), X/319 (probable).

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
Vol. X (2026-12-08): 60 links from the source notes, footnotes and summaries (2 doubtful: X/120, 206).
No earlier citation pointed into 1332–1342.
Vol. X sums (2026-12-09): 99 rows from the stage-3 reading, each quote checked in the text; currencies as
written (marks of Buda, Vienna and Verona under `mk`, with a note; gold ducats `du`). Doubtful: X/101
(pledge made over for good, counted as a sale), X/156 (redeemed with goods worth 100 marks), X/237
(called a gift), X/308 (41 marks). Left out: X/10 and other earlier sales cited inside a charter
(X/281, 299, 460 second sums), X/213 (goods valued at 40 marks), X/238 (redemption), X/295 (repeats the
X/158 pledge; the 133-mark estimate), X/431 and 456 earlier pledges, X/450 (sum illegible).
Priced but filed under another act: X/48, 72, 103, 158, 172, 218, 298, 338, 375, 382, 386, 408, 410,
434, 455 (debts for goods, auctions for debt, settlements, a will, a grant with payment); X/107 and 116
are confirmations of sales.
Vol. X links (2026-12-09): X/148 → VIII/264, X/271 → X/137. About 40 dated notarial instruments cited in
Zadar texts are not entered (year style to check first); undated references are left out.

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
- X/405 (Halász–Miljan 2014, no. 6): 541 words, 3 differences from the OCR, all OCR slips. Their header
  dates Mikić's transcript 22 October 1344, their introduction (p. 124) and the CDC 1340. Open.
- Halász–Miljan no. 5 (23 May 1339, DL 99979) is not in the CDC. Other editions covering 1332–1342 are
  not among the sources.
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

### Blind second reading, Vol. X (2026-12-09)
50 charters of Vol. X (`second_reading.py prepare --volume 10`), read by a fresh agent from the Latin and
the source notes only. Agreement between two machine readings, **not** accuracy.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 48 | 2 | 0 |
| issuer | 49 | 1 | 0 |
| action | 47 | 3 | 0 |
| form | 43 | 7 | 0 |
| text rests on | 49 | 1 | 0 |
| archive | 46 | 4 | 0 |
| prices | 12 charters | 1 | 0 |

Summaries agreed in substance in all 50; places named and links by eye, no place missed that matters.

Settled against the text:
- **Dates.** X/133: the second reader was wrong (*Mathie apostoli et evangeliste* is St Matthew, so 22
  September). X/49: the second reader was right. *Medium quadragesime* is the Wednesday after Laetare
  (X/265 says so in so many words); the edition took the Wednesday before. X/49 is now 18 March 1333
  (edition 11 March) and IX/416 6 April 1330 (edition 30 March). `check_dates.py` now reads the term.
  Project conclusion, in `date_checks.csv`.
- **Form (7).** The second reader marked as "Transcript" charters that survive in later transcripts. That
  belongs under tradition, where ours already had it. `docs/second_reading.md` now says so. X/63 (papal
  protection with confirmation of goods) stays "Confirmation": a judgement call.
- **Archive (4), rule faults, fixed in `classify.py` for every volume:** the Begna archive at Posedarje
  had never matched ("arkivu grof…" came first): 36 charters moved from Other. Körmend (3) and Eisenstadt
  (4) had the same fault. "listine kaptola zagrebačkog" (an issuer) and *Vjesnik zem. arkiva* (a
  journal) no longer count as the Zagreb archive: X/265 Budapest, X/287 Koprivnica (Other); VIII/87,
  IX/413, 419, 427 now unknown (their notes name no archive).
- **Text rests on:** *Liber stat. cap. Zagrab.* is the chapter's manuscript statute book: 8 charters from
  "printed work" to "manuscript book", and its four VIII–IX charters from unknown to Zagreb.
- **Place of writing:** the date-line parser missed a hyphen, a footnote mark and a gloss in brackets
  (X/6, 133, 432; no other charter affected); X/348 *sub Kemluk* mapped to Kalnik. X/133 (Četrtak,
  the editor's Daruvar) and X/6 (Valle Stelpone) stay unmapped.
- **Issuer and act:** X/97 is the Dubrovnik commune's record of a royal Serbian letter: Town, Debt or
  payment.
- **Summaries corrected (both languages):** X/14 (daughter's quarter, not a quarter of the dowry), X/22
  (son John), X/97 (envoy's name, the commune records it), X/250 (doubt: 4 × 60 is 240, the text says
  220), X/447 (doubt: Dragovan called both Jacob's son and his uncle).

Kept as they were (judgement calls): X/178 (consent and restoration as a grant), X/432 (papal exhortation
as an order), X/281 (the earlier 16,000-pound sale is quoted, not counted as a price).

**Open**
- X/120: the chapter statute printed before the ban's mandate is part of our text; the second reader
  read only the mandate. Not separated.
- X/166: the source note's signature says "a. 1321", the text 1335 (archive filing, not a date doubt).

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

## Vol. X readings (2026-12-09, machine, unreviewed)
- 474 summaries (473 by 7 agents, X/405 by hand from Halász–Miljan); 79 carry a doubt. Editor's regest
  wrong or vaguer than the text, as the readers found: X/27, 32, 37, 50, 79, 97, 112, 116, 131, 135, 139,
  140, 148, 151, 153, 156, 157, 161, 162, 186, 191, 205, 206, 245, 254, 276 (chapter of Bosnia, not Bač),
  285, 308, 313, 317, 326, 329, 340, 342, 357, 364, 369, 383, 386, 391, 406 (20 marks, not 30), 408, 412,
  425, 431, 432, 443, 446, 454, 457, 461, 474. Not reread against the Latin.
- Texts that show only the frame of a transcript (summary says so): X/8, 20, 28, 67, 71, 140, 150, 188,
  211, 242, 253, 275, 399, 445, 452. Cyrillic (X/29, 44, 108, 174, 204, 222, 383): summaries lean on the
  editor and say so. X/194 and X/231 print no Latin.
- Places: 1,041 mentions; 455 on the map, 586 not identified. Doubtful links: name matches, and X/32
  Gara = Gorjani and X/322, 331, 333 Terpenya = Trpinja after Engel. X/77 *Varadiensis* is Várad, not
  Varaždin as the reader had it. X/139 *forum de Narento* = Drijeva. *Hobrouac* by Zadar (X/93, 354, 363)
  left unlinked, as IX/235; the Sava (X/22, 27) left off the map like other rivers.
- Places of writing: 5 unmapped (X/88 Chicha, X/107 and 390 Turan, X/312 Topolcha, X/414 Magnalak).
  X/282 *Bichigio* = Bihać is doubtful. X/117 *Wyheluara*: see the literature search below (now Újhely).
- Coordinates entered by hand (not OpenStreetMap): counties, islands, Nagykanizsa, Zvolen, Nerodimlje,
  Dobrušta (approximate), Drijeva.

## Vol. X literature search, batch 1 (2026-12-09, 20 charters)
Doubts found or sharpened by the literature; none changed in the edition's text.
- X/419 date: 1340 rests on an 18th-century regest (Oršić inventory, original lost). Ivančan 1904, 153–154,
  quotes an original division of 1342 with largely the same estates; Ladić 2013, 13, takes the 1342 act as
  a later change. Flagged doubtful in `date_checks.csv`; documents not seen. Summary corrected: John,
  Nicholas and Achk were three sons of Arland (Ivančan). Ladić identifies most estates (Stenjevec, Stubica
  area, Jakovlje); not yet entered as place links.
- X/117 place: *Wyhel*/*Wyheluara* re-identified as Újhely (Sátoraljaújhely, Zemplén), where Engel 2021 lists
  a Pauline friary and an Augustinian friary of St Stephen the King, the two houses of the charter. Project's
  own conclusion; the editor and Kekez 2011, 122, read Novigrad Podravski. Kekez 2015 (Brepols, on Ivan
  Babonić's travels) not read.
- X/291: Ančić 1997, 131 n. 23 (after Katić 1993, 161) reads *de Sa[lona]* where the edition prints
  *de Spalato*. Not checked on the original; text left as printed.
- X/390: Fulco's act is undated; 31 May 1340 and *in domo nostra de Turana* belong to the inserted
  commission. Turana is Turin for Piti (no. 348) but Vrana (Aurana) for Hunyadi 2002, n. 101 (our reading
  of his note). Place of writing left unmapped.
- X/415: places disputed: Gulin 1998 reads *Pukur* as Pakrac (Križevci county as in the text); Ternovácz
  2019, after Csánki, puts Pukor in Požega county. Ternovácz gives the transcript as 17 Aug; edition and
  archive (DF 230366) say 29 Aug. Piti's number is 665, not 664 as cited elsewhere.
- X/410: 21 or 22 Oct still open (Piti 21, archive catalogue DL 35864 22).
- X/76: the archive catalogue dates DL 35178 1332-09-06; the image of the 1402 transcript reads
  *tricesimo tercio*: 5 Sep 1333, as the edition (and Kekez 2011, 122).
- X/95: the English summary had "St Mary's of Boe"; the text has St Maurus on the island of Bua (Čiovo).
  Corrected. Bećir 2021 names the canon John son of Peter Castrafocij.
- X/422: places identified in Sáros county after Engel (Ákos-kindred Mikcsfi, Újvár estate); all doubtful.
- Leads not read: Kekez 2015 (X/117); Hunyadi 2010, 83 and his Academia papers (X/390); Maléth papers
  (X/314); Vručina on the Zagreb chapter statutes, on Scribd (X/390); Kovács 2023 (ELTE, would not load);
  Academia hits on the de Soppe family (X/84). Hungaricana candidates for later: Forgách charters X/37, X/270.
## Vol. X literature search, batch 2 (2026-12-09, 20 charters)
Main new source: the Hungarian regest series *Anjou-kori oklevéltár* (vols. XVII–XXIII, 1333–1339), which
covers the charters kept in Hungarian or Zagreb archives, with archive numbers and earlier editions.
- X/158 date: corrected from 20 June to 17 May 1335 (Anjou XIX no. 272). The letter is dated on the tenth
  day of the term named last (quindene of St George, 8 May) and orders an inspection for the coming
  quindene of Pentecost (18 June). The Hungaricana catalogue (DL 33565) still has 20 June. Summary: Paul is
  judge royal, not palatine.
- X/353 day: 9 Nov (edition) or [8 Nov] (Anjou XXIII no. 681); the day is in neither text. Flagged doubtful.
- X/43: Brković 1990, 45, says Smičiklas's Latin text leaves out a whole line (»dominationi uel dominatori,
  offerimus nos predictum banom et nostros filios masculos et heredes et successores dicto comuni«) and
  garbles the corroboration. Not checked against the original (Dubrovnik, Acta et diplomata saec. XIV
  no. 90); text left as printed. Drino 2006 gives 13 and 15 Feb in the same article.
- X/316: Anjou XXIII no. 32 reads the castellan's castle as Gymus [recte] (Gimes) where the text has
  *Gymur*; Gulin 1998 keeps Gymur. Text and summary left as printed.
- X/136: *Iwang* read as Ivanić (Puskás-Kolozsvári 2023, after Anjou XVIII no. 608), not Ivanec; summary
  changed. Lezkouch and Golgoncha still unmapped; Anjou puts Lezkouch in Körös county.
- X/191: Anjou reads the archbishop's exception as for the *children* (liberi) of Stephen's sons; our summary
  says free tenants. Pachinta = Pačetin (Anjou index); not yet linked.
- X/78: Inferior Pezerie = Donje Psarjevo (Anjou XVII index); not yet linked.
- X/216: the text has *pérceptoris* (accented e, probably an OCR artefact); Hunyadi 2010 prints
  *perceptoris*. Anjou's regest names the Gorgonicha preceptor Vilmos (Guilhelmus) where the text has
  Treullus. Not checked on the image (DF 255655).
- X/54, X/299: Trececi / Tresçi = Tršci and Berberio = Bribir, after Jakšić 2000 (for X/54 the project's
  conclusion). Not yet linked.
- X/295: the redemption price (133 marks, a ferto and four pondera) entered as 133 marks; the pondus is not
  converted.
- Leads not read: Čimin 2020 thesis (X/136), Anzulović on the Bibinje villages (X/80), Ančić on the Cetina
  county (X/437): the Academia downloads did not arrive after the first two of the session. AO III 268 and
  337–338 (X/191, 234; on REAL-MTAK). Klaić 1976, 608 and VAHD 50, 304 (X/437, Google Books snippets only).
  Academia: on the Zagreb chapter's economy and statutes (X/165), on the Kotromanići and Dubrovnik's
  expansion (X/43). Mirnik 2020 (Hrčak) lists many Vol. X charters on banal denars: for later batches.

## Vol. X literature search, batch 3 (2026-12-09, 20 charters)
- X/37 date: corrected from 9 March to 9 January 1333. The dating clause *sabbato proximo post octauas
  strennarum* gives Saturday 9 January; Anjou XVII no. 11, the Hungaricana record (DL 58473) and Matijević
  Sokol 2008, 246 agree.
- X/49 date: the project has 18 March 1333; Anjou XVII nos. 107 and 111, the Hungaricana record (DL 65745)
  and Tóth 2007 have 10 March (the testimony) and 11 March (the act). Flagged doubtful, not changed;
  check the dating clause against the image.
- X/435: Sebők 2005 (Anjou XXV no. 243) confirms the corrected 30 April 1341 (Smičiklas: 31 April).
- X/32: *conuentui monasterii Waradiensis* is the Pécsvárad convent (Kőfalvi 2000, no. 116), not Várad;
  summary changed.
- X/348: Halász 2020 edits Ban Mikch's re-walk of the same estate (9 Aug 1342, not in the CDC). Treating
  it as a sequel to X/348 is the project's conclusion.
- Identifications from the literature, not yet entered as place links: Therdych = Tvrdić and Orbova =
  Vrbova (X/324; the site of Dobra Rijeka is disputed, Katić 2020); Berkus = Brkiševina (X/435, Heller);
  Cheresneu = Črešnjevo/Črešnjevica (X/45, Anjou index, Pavleš 2017); Pordan = Pardan, Valkó county, and
  Chentey = Csente, Bodrog county (X/37); Podgoria = Mihalwelge by the Gračenica (X/366); Dragotin, with
  Brezna not locatable (X/36); Pache in Szerém county (X/49); Zlonyn = Zlonin north of Vrbovec (X/33,
  project's conclusion after Pavleš 2011); Insula Meçani = Žman, Dugi otok (X/430, Škunca 2021);
  Semelnico = Zemunik (X/408, project's conclusion after Ravančić 2004).
- Ravančić 2004: the Hrčak file is a Word document without journal or pages; the citation is incomplete.
- Sebők 2005: the exact thesis URL on the Szeged repository was not kept; only the host is recorded.
- Leads not read: Anzulović 2022 on the Bibinje villages (X/313, Academia 99505864); Acta musei
  Cibalensis 4 (X/42, 53, Academia 801312); the Academia article on the episcopal office in Split, Trogir
  and Zadar 1270–1420 (X/46–47, Academia 83592189); Anjou-kori oklevéltár for 1366 on later Pachey
  proceedings (X/49); JAZU Rječnik XIX 55 (X/324); Pisk, Topografija 64–65 and Pavlinski samostan 94–95,
  Pesty (X/366); Kampuš 1993 (X/37); Praga, Scritti sulla Dalmazia (X/382). No Academia download was made
  this session.
- Nothing found beyond the CDC for X/382 (will of Eufumia de Cadulinis) and X/46–47 apart from the lead above.

## Vol. X literature search, batch 4 (2026-12-09, 20 charters)
- X/122: the print reads *Gesche* (checked on the scan, PDF p. 194); Anjou XVIII no. 476 reads *Gerche*
  (Gercse, Zagreb county). Pavleš 2014, 31 n. 15 takes *de Gesche* as the county of Gušće. Both point to
  Gušće; the spelling is unconfirmed (the copy is in the Liber privilegiorum, DF 283555). Place not linked.
- X/106: the print reads *Mykovceluke* (scan, PDF p. 172); Anjou XVIII no. 154 reads *Mykovteluke*, indexed
  as Mikótelke. Hungarian *telek* makes the Anjou reading likely; check the original (DF 230342).
- X/124: the Latin addresses *magistro Stephano comiti Crisiensi*; Anjou XVIII no. 478 has count Nicholas.
  Stephen son of Ban Paul is count of Križevci in X/106 (April 1334), so the CDC is probably right; the
  project's conclusion, not checked on the manuscript.
- X/131: Gorbonok is Kalinovac in the Anjou XVIII index, Kloštar Podravski (Grabovnik) in Pavleš 2014.
  Not linked.
- X/115: the road from *Rachcha* to St Benedict's church, and Mosina placed between Prugovo and Rača
  (Brdarić 1993, 99) or at Šandrovac (Jakovljević 2015, 205), suggest the estate lay near Rača/Šandrovac.
  The project's conclusion; not linked.
- X/121 and X/129: linked to the two Hungaricana records of DF 283555 dated 22 August 1334 as *probable*; the
  records do not name the addressees, and X/122–128 (the same book) are not linked.
- Places identified in Anjou XVIII and not yet entered as links: Camarcha = Komarnica Ludbreška (X/101, 121),
  Kemluch = Kalnik (X/124), Ochyna = Voćin, Bokoucha = Bakóca (X/125), Garig = Garić (X/127), Zana = Szana
  (X/128), Scinche = Novska (X/129), Blyna = Blinja (X/132), Vinodol beyond the Sava near Hrastovica
  (X/114, also Heller 1980 II, 165). Bavaç = the islet Babac (X/90, Sorić 2008).
- Leads not read: Jakšić, »Zadarska plemićka porodica Martinušić-Pećar«, RFFZd 30 (1990/91) (X/90; Morepress
  shows a bot check); the thesis »Gorski arhiđakonat Zagrebačke biskupije« (core.ac.uk 199709900; X/114,
  132); Podravina 10 on the de Chanow family and Dickenmann 1939 on the name Chanow (X/106); »Regnum i
  sacerdotium« (Academia; X/114); Dies Historiae 7 and »Srednjovjekovni Ivanić« (X/192); the Budor family
  article in Podravina (X/131). No Academia download this session.
- Nothing found beyond the CDC for X/98 (Zadar, vineyard at St Sophia) and X/141 (Scolatura lease).
- X/106, Chanow (follow-up the same day): Dickenmann 1939, 84–85 puts it at Čanjevo near Novi Marof and
  cites this charter. Podravina 10 (2006), 181 reviews Pavleš, »Dva srednjovjekovna posjeda uz potok
  Segovinu«, which ties the family de Chanow to Čanovec near Koprivnica (first sure record 1347). The two
  disagree; the Pavleš article is not read. Not linked.
- Novak 2011 (the Gorski arhiđakonat thesis, downloaded by the user): X/114 at pp. 61, 73; X/132 at p. 162,
  where the charter is dated 5 November 1334. The dating clause (*feria secunda proxima ante festum
  nativitatis virginis*) gives Monday 5 September, as the CDC and Anjou XVIII no. 525; Novak's date is
  taken as a slip (the project's conclusion). Novak places Vrah in the eastern part of Blinja; not linked.

## Vol. X literature search, batch 5 (2026-12-09, 20 charters)
- X/308: two originals exist (Anjou XXII no. 578): DL 33323, printed in the CDC, and DL 101665 (Batthyány
  archive, Ludbreg), in another hand, with a passage the first lacks and other name forms (Rakonuk, Scuha
  Kemsicha, Beerch, Gertan, Welika, Loky, Pribicraycha). The CDC text is not changed; the second original is
  not read. Pavleš 2008, 70 puts the boundary road near Rakovec (Vrbovec–Križevci), which fits Gostović; the
  place link stays doubtful.
- X/384: the CDC heading prints 1346; the dating clause and Anjou XXIV no. 276 give 2 May 1340 (the date
  already used).
- X/394: the CDC printed the 1367 transcript; the original DL 35181 survives and is now linked (not read).
- X/359 and X/360: linked to the two Hungaricana records of DF 283555 dated 17 December 1339 as *probable*;
  the records do not say which is which.
- Place identifications not yet entered as links: Grabroycha = Grabovnica near Čazma (X/359; Koszta 1998,
  after Csánki); *sancte Crucis* = Križ (Keresztúr) in Ivanić county (X/360; Anjou XXIII, Koszta 1998);
  Polisane / Pollissane = Polišane, today Poličnik (X/375, 411; the project's conclusion from Hrvatska
  enciklopedija and Dundović–Roša 2024); Malpello in Zadar not located (Begonja 2017).
- Begonja 2017 cites X/329 as »CD 10, str. 467, isp. 229«; 229 is taken as a slip for 329 (the quoted
  boundary matches X/329).
- Leads not read: Bećir 2022 thesis (repozitorij.unicath.hr; X/364); »The development of the episcopal
  office in Medieval Croatia-Dalmatia« and »La Diplomatie des États Angevins« (Academia; X/249, 364);
  Nekić, »Road to the Royal Court« (Academia) and Nekić 2015 CEU thesis (X/351, 308); Margetić 1983 on the
  tithe (HeinOnline; X/351); Jakić-Cestarić on Paulus de Paulo (Morepress, bot check; X/317); Pisk,
  »Monasterium BV Mariae sub monte Garigh« (Academia; X/394). No Academia download this session.
- Nothing found beyond the CDC for X/243, 246, 315, 317 (Zadar and Dubrovnik private and church acts).
- Cepetić 2015 (found while searching X/376–395) discusses X/147, 190, 266, not the 1340 charters; cited
  for those three. Pisk 2011 cited for X/419.

## Vol. X literature search, batch 6 (2026-12-09, 20 charters, 14 sites)
- X/458 *Vampsane*: Škunca 2021 (after Finka 1977) reads it as va Mžane = Žman on Dugi otok; Skok 1950, 123
  reports Strgačić's guess Tersane/Dragove and calls it unidentifiable. Linked to Žman as **doubtful**.
- X/430 *Mecani* linked to Žman (Škunca 2021); *insula Magna* in X/430 and 458 linked to Dugi otok.
- X/51 *Pestimano* linked to Pašman (Ivšić 2014 lists the charter among the forms of the island's name).
- X/9 *Rokounik* and X/13 *Rakonuk* linked to Rakovec near Vrbovec as **doubtful** (Pajur 2016 cites X/9;
  for X/13 it is the project's own conclusion).
- X/468 *Clenouch* and *Bagacha*: the Klenovec and Bogačevo (Črnec) brooks by Sveti Petar Orehovec (Pavleš
  2011); linked to the place, not the streams, as **doubtful**.
- X/414: Hrg 1977 puts the church of St John the Baptist *de Marocha* at Sveti Ivan Zelina; that this is the
  parish of Iwan in the charter is the project's conclusion. Anjou XXIV reads the place of issue as Magnalak
  (CDC: Velika Lokva); not checked.
- X/364: Petrović 2021 reads *insula Boe* as Brač; the project keeps Čiovo (Bua). Not decided here.
- Leads not read: Strukić 2026 thesis »Komitat Moravče i Zelingrad« (repozitorij.unicath.hr gives a
  certificate error) and Ovčar 2019 thesis (zir.nsk.hr) for X/414; Anjou XII p. 239 and XXVIII p. 187 (X/414);
  Pisk 2022, Castrum Garig (X/418); Anjou XVI (1332; Academia/Scribd, not on Hungaricana) for X/2, 9, 13, 18, 30;
  Mályusz, LK 8 (1930) 87 (X/13); Heller, Comitatus Zagrabiensis (X/55); »Srednjovjekovna sela na bibinjskom
  području« (Academia, X/41); Brgles–Brozović Rončević 2011 (Academia, X/56); Škrinjar thesis on noble violence
  in Slavonia (darhiv). Nekić 2015 CEU thesis: the old etd.ceu.edu address no longer serves the PDF.
- The rarer sites were searched with one OR query over several charters' names; a charter with an unusual
  name form may have been missed there.
- Later the same day (the user downloaded five leads):
  - Ovčar 2019 prints the 1328 Zelina letter that X/414 transcribes (pp. 54–58), and a photograph of the Mikcs
    confirmation for Jastrebarsko (X/381, pp. 51–52).
  - Škrinjar 2015 places X/13 *Rakonuk* at **Rakitovec** (Zagreb county), while Pajur 2016 (for X/9) gives Rakovec.
    The X/13 link to Rakovec stays doubtful, and both readings are in the note.
  - Anzulović dates X/26 »7. X. 1332./1333.«: the year needs a check under `volume-dates` (not done). Her monograph's
    title and year are not verified (`anzulovic_bibinje`).
  - The file »The Oligarchs and the King in Medieval Slavonia, 1301–1342« is Nekić's 25-page article, not the CEU
    thesis. From Vol. X it cites only X/178 (n. 47), and says nothing on X/308 or 351. Not cited: its journal is not
    verified. The thesis is still not obtained.
  - Strukić 2026 was not downloaded (no file).

## Vol. X literature search, batch 7 (2026-12-09, the 20 charters of batch 1 on the newer sites)
- X/314, 34, 35: the CDC prints Theiner. Monumenta Vaticana Hungariae I/1, *Rationes collectorum* (1887) is a newer
  edition of the registers, and Monumenta Romana episcopatus Vesprimiensis II (1899) 90ff. opens with the same
  words as X/314 (at least its Veszprém part). Neither has been compared; under the rule a newer edition replaces
  the CDC text (`volume-dates`). Not done.
- X/87: Anjou XVII nos. 517–518 give an edition by Ljubić (Listine I, 418–419) from the Diplomatarium
  Sibenicense (Vienna), not read. Burić 2009 dates the final division of Bosiljina to 1333; that this is X/87
  is the project's reading.
- X/361: Anjou XXIII no. 747 names Thomas of the Csór kindred, count of Liptó and castellan of Csókakő, and
  Petew castellan of Cherög (Čerević); these persons are not yet in `persons.csv`.
- Leads not read: Antoljak 1972 (Radovi Zadar, morepress.unizd.hr; not on the download list) on the 1338 copies
  of the Split montaneum (X/291); Fedeles 2023 and Rácz 2013 on Galhardus (X/314); F. Romhányi 2019 and 2022,
  Szűcs 1986, Jelaš 2018, Kolesarić 2021, Bobonja 2023, »Berkasovo in the Middle Ages« (X/34, 35); Novák 2015
  (X/422); Juran 2015, Novosel 2018 (X/84); thesis »Zadarski sud Curia maior ciuilium« (ser Miche de Rosa as
  commissary of Phylipus de Rosa, X/281); Antoljak 1954 (X/281); Benyovsky Latin (X/10); Krčelić 1770, 26 and
  Jerković 2011, Vručina 2023 (X/353); Borosy 2005 (X/350, 361); Pór 1890 and Wertner I 212 (X/361).
- Internet Archive (full text) and RI-OPAC (Anubis bot check) are logged `blocked` for all 20; RI-OPAC may need
  the user to open it by hand.
- Rarer sites were again searched with OR queries over several charters.


## Vol. X literature search, batch 8 (2026-12-09, 20 charters never searched, 14 sites)
- X/119: text replaced by Lučić 1977, no. 15 (newer edition from the original). Lučić reads *indictione quinta*,
  the CDC *quinta decima*; neither gives 2, the number for 1334. Lučić cites an earlier edition, Cremošnik,
  »Notarijat Lastova u srednjem veku«, JIČ 5 (1939), 20–21: not read. Lučić 1975 (Lastovo I, downloaded) holds
  nos. 1–13 to 1332 but not X/5 or X/25, which are not compared.
- X/107: the recipients follow Majnarić (HBL, Lapčani) and the Latin: Farcastus (Vuk) son of Hemin, and Juraj and
  Heme, sons of the late Hemin. Summary changed, doubt kept; Grabrovnik linked to the Lapac area (doubtful).
- X/77: summary changed from Varaždin to Várad (Oradea), after Petrović 2021 and Hrvatska enciklopedija.
- X/88: Krmpotić 2025 dates the Sep charter 1331 (ST I, 51), while Anjou XVII no. 550 and Antonić 2021 give 1333:
  probably his slip. Antonić's thesis (settlement system, 213–214) on the site of Šep: not read.
- X/68 → X/111: that the privilege of 2 June 1334 (Anjou XVIII no. 265) is the one promised in X/68 is the
  project's reading of the two regests (link marked doubtful). Čakovec's first mention in 1333 (Frančić–Žagar
  Szentesi 2008) is likewise linked to X/68 by the project.
- X/93: Obrovac by Zadar (new place, approximate, between Babindub and Bibinje, after Klarić 1935); *Garbani* not
  linked (Klarić: = *in Grebba*, 1326).
- X/59: the English summary may need checking against Anjou's regest (Paul son of Daach, comes terrestris).
- Leads not read: Inchiostri 1929 on Nicolò Matafari (X/77, RI-OPAC); Budak 1984 (X/77); a CEEOL article on the
  1334 charters of Ban Stjepan II (X/139); Antonić's thesis (X/88).
- Nothing specific found for X/58, 82, 92, 100, 104, 109, 130. RI-OPAC answered this time (no bot check).


## Vol. X literature search, batch 9 (2026-12-09, 20 charters never searched, 14 sites)
- X/155 *Zombothel*: the Anjou XIX index puts it in Zala county, but Anjou XXIV nos. 207 and 591 show Margaret's
  family (Boztyh/Bozteh, Zalascig) among people of Körös county before the Čazma chapter. Whether Zombothel lies
  in Slavonia is the project's inference only; not linked. Anjou XXIV and XXV also call Clara the widow of Chamaz
  (son of Olthman) of Dampnicha and daughter of Ladislaus son of Reynold of *Rozgun*, while X/155 says *Boztyh*.
- X/190, 198, 200 (and summaries of the Čazma group): the Latin and Anjou XX read *Gergus* son of Alexander; our
  summaries say George. Gergus may be Gregory: not changed, to check.
- X/186: *Grubogna* is a Zadar family name, not a place; the place mention should go. A 1959 inventory
  (Zbornik Historijskog instituta JAZU 2, 303, seen only as a Google Books snippet) seems to call Canino the
  wife's father; the text has *eius sororis* (sister). The same inventory gives X/144 as D-III-98. Not read.
- X/178: three Hungaricana records of 30 November 1335 in the Liber privilegiorum (30403–30405) cannot be told
  apart; no link recorded. Peek = Pecki and Berezd = Brest Pokupski (doubtful) after Novak 2011: not linked.
- X/179: Hungaricana link 30406 (transcript of 1337) is probable, not certain. X/200 and 201: the two Požega
  records (30905, 30906) are linked one each without telling them apart.
- X/143: Anjou XIX no. 68 says Ladislaus also acted for Peter son of Valentine (*kisfiát*); the CDC summary does
  not name him. Pavleš 2024 places Račica around Bačkovica (his reading); linked doubtful.
- X/156: Tarnuk = Tárnok in Valkó county (Ternovácz, Csánki); Engel's Tovarnik is the gazetteer point, doubtful.
- Leads not read: Jerković 2017, »Što znači pobuniti se protiv biskupa« (Res novae et seditiones, 47–66) for the
  Čazma rising (X/190–201); Koszta 1998, 12 (X/200); Bónis–Balogh 99–100 (X/190, 197, 198); Komitat Moravče i
  Zelingrad (unicath repository, X/188); for X/184, Kekez 2016, *Pod znamenjem propetog lava*, 152–153, Kristó 1988
  (Az Anjou-kor háborúi), 87, and Skorka 2017 (the Kőszegi in Habsburg service), all cited by Gavrilović 2025 (now
  downloaded and read: he dates X/184 6 January, a probable slip for 7 January); Timár 1982 on Pécs clergy (X/159, Noky); Doc. Trans. III 349 (X/156); Karácsonyi on the Gatal
  kindred (X/143); Sperling–Wray 2009, 73 (Varicassis family, X/145).
- Blocked for these 20: JSTOR, RI-OPAC; Internet Archive full text for all but X/155, 184; CroRIS (bot check).


## Vol. X literature search, batch 10 (2026-12-09, 20 charters never searched, 14 sites)
- X/202: Anjou XX no. 321 dates it 4 August 1336 (*in festo B. Dominici conf.*); the CDC and Hungaricana say
  5 August. Kept at 5 August because St Dominic's feast was kept on 5 August before 1558; this is the project's
  conclusion from general knowledge of the calendar, without a source cited yet. To confirm (Szentpétery's chronology).
- Gorbonok/Gorbonuk (X/202, 213, 230) linked to Kloštar Podravski as certain, after Heller 1978, the Anjou XXI index
  and Pavleš 2014 (who calls it Grabovnik). The Anjou XVIII index says Kalinovac (see batch 4); a Vjesnik 18 (1916)
  hit names it Grbovnik. Breg = Koprivnički Bregi rests on Pavleš 2014 (»kraj Bregi u blizini Koprivnice«) and Engel:
  doubtful.
- X/230: Škrinjar 2015 says Ban Mikcs annulled the sale; the text records only the protest and a prohibition,
  with a suit to follow. Our summary follows the text.
- X/270: Csánki gives DL 9717, while Anjou XXI gives DL 58 496 (Forgách archive) and Hungaricana has the record under
  58 496. Chokakw = Csókakő (Fejér county) is the project's identification: doubtful. Heller, Comitatus Sirmiensis 36
  (Chukuta 1337) was seen only as a snippet; Bocsi, »Csókakő vár az írott források...« (Arrabona 44) could not be
  read in the browser (PDF): lead.
- X/277: Raduhova vaas lay south-west of Suhovare after Hilje 1995 (72); not linked (no place yet). Skok 1950
  mentions the village (1338, Luka county) only in passing (page not taken from the Internet Archive text).
- X/284: Petrović 2021 gives 15 April 1338 (the edition's day) for the summons; our date is 14 April (XVIII kal. Maii).
- X/223: Aryauicha = one of several Orljavicas in Požega county (Bösendorfer, local OCR); not linked.
- Leads not read: Vidal, *Benoît XII. Lettres communes* (nos. 5031 for X/240, 6276 for X/284; probably also X/205,
  283); Kukuljević 1886, Rad 81, 52–53 (X/240); Delaville Le Roulx, *Les Hospitaliers à Rhodes* 58 (X/240); Skok 1926,
  Južnoslovenski filolog (X/277); Revue des études slaves 8 (1928) index, Raduhova vas 302 (X/277); Esztergom chapter
  archontology (MolDigiLib Sub 09, 173) on Gregory, provost of Čazma (X/283).
- Blocked: Google Scholar for X/255, 268, 284 (CAPTCHA). Hungaricana not searched by date for the Dalmatian and
  papal charters (X/205, 209, 228, 229, 240, 244, 255, 268, 277, 284, 286, 288): no DL/DF number known.

## Vol. X literature search, batch 11 (2026-12-10, 20 charters never searched, 14 sites)
- X/301 **redated to 29 September 1368** (Anjou LII no. 739), after checking two witnesses: Nicholas of Lendva,
  called ban in the text, was ban of Slavonia only from 1343 (Zsigmondkori oklevéltár V, index 691), and the
  archbishop John of Kanizsa, one of the four sons of John son of Lawrence acting here, was born about 1350 (Végh 2006,
  159). The printed date line stays; the ID stays. Engel's genealogy itself was not seen (not online free). That the
  copy misread LXVIII as XXXVIII is the project's guess.
- X/293: Anzulović gives 19 July (167 n. 120) and 17 July (181 n. 211); our date is 19 July from the edition. Not
  checked on the scan.
- X/337: Porčić 2017 (no. 55) is a newer edition (Belgrade, SANU). Only the English summary (p. 327) was read; the
  text and its page were not found in Google Books (search inside gave no hits). Per the rule, its text should replace
  the CDC text once read: to do.
- X/340: the archive regest calls the seller Jakov Stojčić; our regest_hr (from the edition) says Jakov Ramčić. To
  check on the scan. Boccano = Bokanjac rests on the archive's regest (»Bokanjačko blato«).
- X/311: Heller places Veliuerch only with a question mark near Miholjanec; not linked. Kamarcha left as it was.
- X/292, 294: the buyers Michael and Zoilus, sons of the late Blasius de Soppe, matched to the sons of Blaž de Soppe in
  Nikolić Jakus 2018: the project's identification.
- X/341: Butina linked to Nadin as an area (Majnarić 2005: a locality by Nadin; exact spot unknown).
- Read after the user's yes (2026-12-10): Bartulović et al. 2022 (ResearchGate copy; the Rijeka repository showed a
  robot check) and Pavičić 1968 (found on Hrčak): both cited for X/334 and 339.
- Downloaded by the user (2026-12-10, Downloads folder; copies in `sources/secondary/`, only the PDF taken from the
  Academia ZIP, the installer left alone): Nekić 1997 (cited, X/334, 339), Jurinić 2021 (cited, X/343; her Slovene
  text says 1393 for 1339), Vručina 2023 (cited, X/321; Tupal not mentioned), Grbavac 2008 (nothing: its Zoilo is a
  different man), »Pojava profesije mercator« (nothing for X/298). Porčić 2017 found by the
  user on the SANU repository (DAIS) and downloaded: its no. 55 now replaces the CDC text of X/337 (reads *merçati*,
  markets, where the CDC has *arcenti*; summary rewritten).
- **Porčić 2017 taken over for 23 more charters (2026-12-10):** VIII/18, 19, 66, 79, 284, 439, 469; IX/125, 177, 217,
  227, 231, 236, 249, 363; X/69, 97, 99, 174, 204, 222, 369, 383 (the first count of 20 missed VIII/19, VIII/439, IX/231).
  The book's Cyrillic font has no Unicode map: `pipeline/porcic.py` reads the letters from the glyph ids (map made from
  a glyph sheet) and rebuilds word spaces. Checked against page images by eye on three pages (no Cyrillic OCR model
  here) and the Latin/Italian parts against Tesseract. Open, to look at:
  - **Cyrillic not checked by OCR.** A Tesseract `srp` model would allow a machine comparison (download needs the
    user's yes). Porčić's underlining (probably letters written above the line) is lost.
  - **Mixed texts:** VIII/284, VIII/439, IX/217, IX/363 keep the CDC's Latin register note (Porčić prints only the
    letter); the OCR flags of that Latin part are no longer shown, because the build skips flags of replaced texts.
  - **Dates changed after Porčić:** VIII/18 1301 → 14 Sep 1302; VIII/19 day 14 Nov 1301; VIII/66 → about Aug 1303;
    IX/177 1325 → 22 Jan 1333; X/174 Oct 1335 → about 23 Oct 1336; X/204 and X/222 now ranges 1332–1344 and
    1331–1345 (doubtful, stored by the first year). **IX/363 back to 14 December 1328**: the earlier change to
    14 September is withdrawn (the receipt is for tribute due on St Demetrius's day just past).
  - **Places in the newly readable Cyrillic texts** are not yet recorded (e.g. Vrhlab, Brskovo and Rudnik in VIII/18;
    Polog, Prevlaka, Posrednica, Neretva in IX/177; Obod in X/174; Nerodimlje in X/204; Danj in IX/231). The old
    quotations of Dubrovnik, Brskovo, Rudnik, Novo Brdo etc. were moved to Porčić's spellings.
  - X/337's Nerodimle is still a doubtful, unlinked place: Porčić reads Nerodimlja.
- Leads before the downloads (kept for the record): D. Nekić; P. Jurinić, *Pavlini i njihovi samostani* (X/343; PDF did not load); Grbavac,
  »Zadarski plemići kao kraljevski vitezovi« (X/292, 294; zdjp.si blocked); Academia: »Pojava profesije mercator i
  podrijetlo trgovaca u Zadru« (X/298) and »Gospodarski sustav Zagrebačkog kaptola u 14. i 15. st.« (X/321, 343).
- Blocked: Google Scholar for all 20 (CAPTCHA). Hungaricana not searched by date for the Dalmatian, Senj and Serbian
  charters (no DL/DF number known). Ortvay's year and volume not checked on the title page.

## Vol. X literature search, batch 12 (2026-12-10, 20 charters never searched, 14 sites)
- X/349: two date clauses (Čazma, Sunday before the Nativity of the Virgin = 5 September 1339; the added clause at
  Ivanić, Friday before St Gall = 15 October). Kept at 15 October as the edition and Bónis–Balogh; Anjou XXIII no. 533
  dates by the first. The Hungaricana record 32822 (Liber privilegiorum, undated 1339) is linked as *probable* only.
- X/349: Zredahel linked to Velike Sredice after Heller 1978 (223–224); still marked doubtful. Pavleš 2014 places a
  Zredahel of a boundary walk there too; that it is the bishop's free village of this charter is the project's step.
- X/345: our summary followed the text (»fratrum Heremitarum, ordinis sancti Augustini«); Dobronić, Jurinić and the
  regest of X/343 make them the Paulines: summary changed. Tupal still unlinked: Dobronić puts it across the Sava from
  Trnje near Otok and Otočec, Jurinić by Remetinec. Anjou XXIII reads an island at the king's port *and* a land Tupal.
- X/420: Hrg 1977 names the claimant Benedict Munduk; the charter and Anjou XXV have John son of Benedict Munduk.
- X/426: the edition's heading dates the copy 22 July 1342; the text has »die vigesimo mensis iulii« (checked on the
  scan, p. 604). The English summary says »the see keeps ownership«, the Croatian »Svetoj Stolici« (Holy See): to check.
- X/406: Kernyn not located (Heller 1978, 116: named with Botinac and Martinac Trojstveni).
- Read after the user downloaded them: Pleše 2011 and Pisk 2011 (Radovi ZHP 43), cited for X/399: the 1329 grant is
  Podgorje/Mihaljevac by the upper Garešnica (not linked as a place). Also cited for X/394 (the batch 5 lead): Pisk calls
  Descen's family (de Gersenche) nobles of Gračenica, Pleše of Garešnica; Gersenche stays unlinked until this is settled.
- Unread leads: ResearchGate »The Oldest Tithe Registries of the Glavnica District« (X/420); Bogović, Senjski zbornik 42–43 (X/426);
  Ječmenica 2013, Stefan Dušan i Dubrovnik (X/204, 222); Po starom Moravču p. 23 (X/420, snippet only).
- Blocked: Google Scholar for all 20 (CAPTCHA). The State Archives in Zadar has only the St Krševan and St Dominic
  parchments online; none of the Zadar deeds of this batch is in the St Krševan list.

## Vol. X literature search, batch 13 (2026-12-10, 20 charters never searched, 14 sites)
- X/444: which Ostrovica? Linked to Ostrovica by Bribir (doubtful). For it: the indulgence is »dummodo diocesani
  consensus interuenerit«, so the churches lay outside the Krbava diocese, and Bishop Radoslav was a Franciscan of
  Bribir (Žugaj 1996); the original is in Zadar. Against: kosinj.com (no author named) places the churches at Ostrovica
  Buška in Lika and quotes the date as 26 June (the text has 27). The reasoning is the project's own.
- X/456: the edition prints »denariorum paruorum veronensium«; Anjou XXV and Ternovácz read denarii of Verőce
  (Virovitica). Not checked on the scan or the original (DL 40869). The seller is read as Golub son of Elywer
  (Oliver) by both; summary changed. Predesinch placed at Pleternica after the Anjou XXV index (area, doubtful).
- X/6: »in valle Stelpone« = Stupin near Rogoznica after Skok (etymology only); a CORE PDF (14464070, title unknown)
  says the 1332 league was made »u Stupinu kod Rogoznice«: not opened (robot check). Lead: Birin 2006 (doctoral
  thesis on Knez Nelipac), cited by Ivić for this alliance.
- X/467: DL 35850 is an original of Ban Mikcs of the same day; not compared with the text the edition took from the
  1353 confirmation. Anjou XXXVII calls John son of Dionysius a former ban (the edition: palatine). Anjou XXVI no. 94
  not read. Nespesa (Nespeš) in Glaunicha, the land concerned, is not in the edition's text.
- X/15: Škunca's inventory heads the entry 13 May 1332, its own text and the edition say 15 May.
- X/3: Gulin and Škrinjar name the brothers' father's family »Večeren« / the nephew »George son of Gymzyn«; the
  edition's Gressenche is not identified.
- Read after the user's yes: Vrkić in Bekić et al. 2017 (X/15): the licence is read either as burial of twelve
  noblewomen or as their reception into the convent (Šarić-Šušak et al. 2013, not seen); the text (»ad sepulturam«)
  supports burial, as our summary has it (the project's judgement). Strukić 2025 (X/467): the confirmed grant is
  John son of the palatine Dionysius's of 1295 (CD VII no. 196) for Nespeš in Glavnica; Moroucha linked to Moravče
  county (doubtful). The »palatine« in the edition's regest vs »son of the palatine« stays open.
- Unread leads, full titles: Tatjana Šarić-Šušak, Zdenko Polegubić, Marija Kero, *Samostan klarisa Svetog Nikole
  1202–1798. Arhivski popis i registar* (Zadar, 2013), p. 32 (X/15); Ante Birin, *Knez Nelipac i hrvatski velikaški
  rod Nelipčića*, doctoral thesis (Zagreb: Filozofski fakultet, 2006; mentor Tomislav Raukar) (X/6). Also: Anjou XIX pp. 332–334 (the 1335 letters in X/457); Anjou XXVI no. 94 (X/467); Zbornik Historijskog instituta 1959,
  p. 319 (X/467, snippet); Ćirković on the Ston tribute (X/474, Scribd snippet).
- Not looked at: Hungaricana by keyword for the Dalmatian acts (X/1, 4, 6, 7, 11, 15, 429, 444, 455, 460, 471, 474);
  Anjou XVI (1332) by date for X/3, 8, 12, 14. Internet Archive full text found nothing, but only for combined queries.
- Read after the user downloaded them (batch 13): the CORE PDF is Stipe Gunjača, »Tiniensia archaeologica historica
  topographica II« (41 n. 117: the 1332 league made »u Stupinu kod Rogoznice«), cited for X/6; its journal and year
  are not on the scan (probably Starohrvatska prosvjeta, ser. III): to confirm. Sima Ćirković, *Istorija
  srednjovekovne bosanske države* (Beograd: SKZ, 1964), 92 and 127, cited for X/474 (the 500 perpera of Ston, 1333).
- Read later (batch 13): Anjou XIX no. 733 (X/457: the 1335 toll grant; Iwangh called the bishop's island) and Anjou
  XXVI no. 94 (X/467: DL 35850 is the original, so the image link is now `charter`; John is the son of the late
  palatine Dionysius, so our summary was corrected; the 1353 copy is DF 230242). The »palatine« doubt is closed.
- Tamara Šarić-Šušak and Marija Kero, *Samostan klarisa sv. Nikole 1202.–1798. Regesta i arhivski popis* (HR-DAZD-339,
  Zadar 2014; the user's download): cited for 26 charters (the St Nicholas originals in Zadar, Vols. VIII–X, matched
  by the edition's signature »sv. Nikole no. N«). X/15 there: »some noble ladies may be enclosed in the convent«;
  the text says »ad sepulturam«, so the burial reading stays (the project's judgement). The register's years differ
  from the edition for VIII/270 (1312 v. 1313), X/38 (1323 v. 1333), X/48 (1332 v. 1333), X/91 (1332 v. 1334) and
  X/52 (1330 v. 1333): not checked, edition kept; most look like slips or uncorrected Zadar years. It calls VIII/270
  and X/91 unpublished. Its no. 179 is a second original of X/430 (same day, another lessee): not in the edition's
  note. Entries 163–174 have no CDC signature match and were not looked at.

## Vol. X literature search, batch 14 (2026-12-10, 20 charters never searched; not all 14 sites)
- X/29 (Ban Stephen and Dubrovnik): date changed to 15 August 1332 after Stojanović 1929 no. 51 (read only in the
  Internet Archive's poor OCR text), the Dubrovnik archive's list and the bosna.hr translation; 23 October 1332 is the
  Dubrovnik copy. The stored place stays »U Dubrovniku« (the copy's); the ban's act names no place in Stojanović's
  heading. **To do:** take over Stojanović's text (`editions.csv`, `edition_texts/`): it needs a Cyrillic reading of
  the scan (no Serbian/Church Slavonic Tesseract model in `tools/tessdata`), and the page range of no. 51 (from p. 43).
- X/22, 27: Supluncha castle = Stupčanica (Anjou XLIII index, for 1359) and Zenchee/Zenche = Szencse, today Novska
  (Engel: Szencsei of the Tibold kindred, at Fejérkő from 1332): both the project's own conclusions, linked doubtful.
  Dujmović 2018 makes the river Supluncha the Ilova; Stupčanica (Papuk, Đulovac) fits that, but the castle's county
  in 1332 (Križ) is not checked. Coordinates are those of the Stupčanica peak.
- X/20: Wertner 1897 says the privilege the Bač chapter transcribed was the kings' donation to John son of Ajnárd II
  (Wertner's reading); our summary says only »a privilege on certain possessions«. Not changed.
- X/61: the Hungaricana record 24985 (DF 256118) is catalogued as the Fehérvár report of 1328 in a 1333 transcript, while
  Anjou XVII gives DF 256 118 as Louis I's transcript of 1352; linked as probable, image not looked at.
- X/25: Lučić 1974 uses the dowry (eight gognai in eight plots); his footnote numbers were read from OCR.
- Unread leads, full titles: Ćiro Truhelka, »Slavonski banovci«, *Glasnik Zemaljskog muzeja u Bosni i Hercegovini* 9
  (1897) (X/57, Scribd snippet only); Luka Štefan, »'Moneta regis pro Sclavonia' iz ostave Mekiš«, thesis (Zagreb:
  Filozofski fakultet, 2018; darhiv) (X/57); the doctoral thesis *Istorija Bača od poznog srednjeg veka...* (NaRDuS,
  Novi Sad; X/20, 28); György Fejér, *Codex diplomaticus Hungariae* VIII/3, p. 597 (X/22, an older edition);
  Anjou-kori oklevéltár XVI (1332) for X/20, 22, 27, 28, 31 (not located online).
- Not looked at: Google for X/31, 48, 52, 60, 61; Academia, Hrčak, CEEOL, repositories, ResearchGate for all but the
  Supluncha group and X/17, 19, 21, 23; Hungaricana Library, Internet Archive, full view, JSTOR, RI-OPAC for most.

## Vol. X literature search, batch 15 (2026-12-10, 20 charters never searched; not all 14 sites)
- X/73: the printed text (Lucius, Farlati) dates it »17. kalendis augustii« (16 July 1333); Anjou XVII no. 355 reads
  »XVI. Kal. Aug.« (17 July), as Fejér VIII/3 dates it. No original known; kept at 16 July, flagged in `date_checks.csv`.
- X/71: Anjou XVII dates Louis I's confirmation 25 March 1352, the edition 21 March 1352 (as do the Hungaricana
  records: 1352-03-25). Not checked on the scan of the edition or the charter. In Kampuš 1993, p. 4, a note quoting
  N. Klaić on a charter »forged« in the Zagreb chapter follows the citation of this act; whether Klaić meant the
  Turopolje charter of 1279 was not checked (Klaić's text not read), so it is not cited.
- X/62: Anjou XVII places the damaged original in the Zagreb chapter archive (4. 29, DF 255 426); the edition says the
  town archive of Zagreb. Not resolved.
- X/63: Anjou XVII and our summary call the house the Augustinian monastery of the Blessed Virgin Mary in Zagreb; the
  edition's old signature (»conventus Remethensis«) suggests the Pauline house of Remete. The project's own
  question, not checked in the literature.
- X/79, 83, 85: the Hungaricana records (Diplomatarium Sibenicense, now in Šibenik; DF 289 135) are linked as probable
  without opening the images; X/79's record names Donatus Contarenus as issuer, the edition a Venetian council
  decision. Ljubić's and Wenzel's texts (from the Diplomatarium) were not compared with the edition's Trogir copy.
- X/48: Paulus de Galcigna taken to be the procurator of the commune (HBL »Calcina«): the project's identification.
- Unread leads, full titles: *Rad Jugoslavenske akademije znanosti i umjetnosti* 49 (Zagreb, 1879), on DiZbi HAZU,
  a passage on Ban Mikac's tithe order of 1333 (X/74; article and page not identified); Petra Vručina, »Okolnosti
  nastanka Statuta Zagrebačkoga kaptola: korporativni identitet pod okriljem anžuvinskog archiregnum-a«, in a volume
  on the Angevins (Academia.edu) (X/89); a Dabar thesis »Statuta Zagrebačkog kaptola: kontekst nastanka i strukturno...«
  (hrstud:2919) (X/89); Bruno Škreblin's thesis on the urban elite of Gradec (dr.nsk.hr, hrstud:973) (X/62, 64);
  Milan Šufflay et al., *Acta et diplomata res Albaniae mediae aetatis illustrantia* I (Vienna, 1913), which may
  print X/75 (not located online); Anjou-kori oklevéltár XVI (1332) for X/31 (not on Hungaricana).
- Not looked at: Google for X/31, 52, 63, 69; Google Books, Academia, Hrčak, CEEOL, JSTOR, full view, repositories,
  ResearchGate for all 20.
- Later (same day, on the user's yes): downloaded and read Tkalčić 1879 (Rad JAZU 49, DiZbi; cited for X/74, p. 199)
  and Vručina 2022 (Academia; cited for X/89). X/74: Tkalčić's footnote gives the Liber privilegiorum fol. 30, Anjou
  XVII f. 20b (not checked). X/89: Vručina ascribes the vineyard rule to Bishop Ladislaus; the edition and Anjou XVIII
  have the chapter as issuer (»A zágrábi kápt. elrendeli«). Not changed; the text was not re-read for this.

## Vol. X literature search, batch 16 (2026-12-10, 20 charters never searched; few sites)
- X/134: the register dates the order »XI. octobris, II. indictionis«. With the Neapolitan indiction from 1 September,
  indiction 2 is September 1333–August 1334, so 11 October would be 1333 (the project's reckoning). `dates_read.csv`
  had it as agreeing. Flagged in `date_checks.csv`; Wenzel's text and Anjou XVII (1333) not checked.
- X/94: Anjou XVIII no. 38 gives the sender as »[I.] Károly Róbert« (Charles I of Hungary), though its sources are
  Makušev and Rački from the Naples registers; the edition has King Robert of Naples. Not resolved (the project
  thinks Robert of Naples more likely: John of Durazzo was his brother).
- X/111: Monumenta ecclesiae Strigoniensis III no. 358 prints the full text from the 1504 transcript. A newer edition
  than the CDC (which took Fejér's): not compared, not taken over. The volume's editor and year ([1924]) were not
  read on its title page (the site's viewer did not scroll); the year is inferred from the dedication to Cardinal
  Csernoch's fiftieth year as a priest.
- X/140: Hungaricana has no record of its own for the Esztergom chapter's transcript of 1334; linked as probable to
  the 1346 transcript that contains it (DF 256 333, record 39394).
- X/108: Porčić's text taken over (decoded and checked against the page images, pp. 218–220). His Latin-letter names
  (Žunje Vlkasović, Žunje Žurgović, Nikolica Martinušević) not matched to the Dubrovnik nobles' Latin names.
- Unread leads, full titles: Nella Villanti, »Lo spazio commerciale marittimo di Ragusa (Dubrovnik) nel Trecento«,
  doctoral thesis (Università di Trieste, arts.units.it) (X/94); Dezső Csánki's chapter on the castles of Slavonia
  (Arcanum, X/111); *Turul* 51 (1937) (EPA, X/111); *Borsodi levéltári évkönyv* 5 (Miskolc, 1985) (Hungaricana Library,
  X/111).
- Not looked at: see the batch's entry in `docs/volumes/cdc_vol10_1332-1342.md` (most sites for all 20).
- Second pass (same day, the other sites):
  - X/108: Acta et diplomata res Albaniae I (Thallóczy, Jireček, Šufflay, Vienna 1913), no. 777, p. 231, places Dobrušta
    in the nahija of Prizren (with Ducić and Jireček), against Daničić (Dobruša near Cavtat) and Novaković (Dobruš near
    Nikšić); the JAZU Rječnik II, p. 539, gives the two older views. Our pl-1308 (42.300, 20.620, near Prizren) fits the
    Acta's view; the location is not certain, and nothing was changed. The same volume is the open batch-15 lead for X/75
    (Google Books id g4bUAAAAMAAJ, full view): not yet read for X/75.
  - X/113: Farlati, Illyricum sacrum VII, p. 552, prints the letter from the Vatican register, dated as ours (16 June
    1334). Its text was not compared with the CDC's.
  - X/147: Anjou XIX no. 174 (p. 84) and Hungaricana record 29846 (DF 283 555, the copy in the bishops' Liber
    privilegiorum). Images not opened.
  - Blocked: Google Scholar for all 20 (robot check); the Hrčak search for X/94, 111, 118, 134, 140; zir.nsk.hr
    (robot check) for Antonija Rilović, »Bračni i mirazni ugovori u srednjovjekovnoj Dalmaciji«, thesis (2026), whose
    snippet lists X/137 and a Zadar act of 5 June 1335.
  - Unread leads (downloads need a yes): Zrinka Nikolić Jakus, »Obitelj dalmatinskog plemstva od 12. do 14. stoljeća«,
    Acta Histriae 16 (2008), 59–88 (Academia; X/110, 137); A. Ćulibrk, »Sklapanje braka na području srednjodalmatinskih
    komuna«, thesis (FFZG repository; X/137); Mario Grčević, »Ime "Hrvat" u etnogenezi južnih Slavena« (2019) and
    Miroslavić, »Vjerske prilike na prostorima teritorijalne ekspanzije…« (2020) (Zagreb repository; X/108); Dejan
    Ječmenica, »Druga stonska povelja kralja Stefana Dušana«, Stari srpski arhiv 9 (2010), 53–56 (reff.f.bg.ac.rs) and
    his doctoral thesis »Stefan Dušan i Dubrovnik« (Belgrade, 2013) (X/108); Marko Jerković, »Što znači pobuniti se
    protiv biskupa u srednjem vijeku…«, in Res novae et seditiones (Zagreb: Hrvatski studiji, 2017), 47–66 (X/147, cited
    by Vručina 2023); Egyetemes magyar encyclopaedia IV (1862), p. 975 (full view, X/111).
  - Downloads (user's yes, 2026-12-10) read: Ćulibrk 2021, Grčević 2019, Miroslavić 2020, Ječmenica 2010, Nikolić Jakus
    2008, Villanti (thesis). Ćulibrk's n. 96 cites X/271 as »sv. 8.«, pp. 362–363, no. 271 (the pages and number are
    Vol. X's): recorded for X/271 (the project's reading). Ječmenica 2010 names the X/108 envoys: Žunj Žurgović = Junius
    de Georgio (after Mahnken), Nikolica Martinušević son of Nikola; Žunj Vukasović is referred to SSA 8 (not read).
    Villanti does not cite X/94. Jerković 2017 (X/147) still unread.
  - Rilović 2026 (thesis by Alma Rilović, not »Antonija« as first written) read: cites X/82, 137, 148, 186, 224, 225,
    271, 286, 442. Her list of deeds (p. 81) dates X/82 1 Dec 1334, X/148 5 June 1335, X/186 13 Jan 1335 and X/286
    16 April 1338; the edition has 1333, 5 April, 1336 and 26 April. Not taken as evidence (X/148's text reads »aprila«
    in the heading; X/186 looks like the Zadar year left unconverted); nothing changed, not checked on the scans.
  - Still not searched: CEEOL, JSTOR, Archive, full view, repositories, ResearchGate and RI-OPAC for some of X/94, 111,
    112, 118, 134, 135, 140, 142 (see `searches.py known`); Hrčak after the block.
