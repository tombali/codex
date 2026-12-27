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

### Vol. XI (2026-12-22)
All strong word flags were read on the scan sheets (`ocr_corrections_vol11.csv`), by ten agents, one batch each,
including the Cyrillic of 290 and 292 and the footnotes. Still open:
- Unreadable or cut off: XI/326 source note, a Glagolitic date and word (3 words); 410 »infras<«, »condil« (PDF
  p. 551 is cut off at the right margin, as is p. 403, which affects 298/299).
- 91 strong flags in 68 Latin charters, mostly words not found on the scan by the text layer that read as
  good Latin; doubtful: 184 »sic dimtam« (dirutam?), 194 »per girrum«, 234 »est reperoperis effectu«.
- All weak flags (4,203); the eight charters in `non_latin.csv` (290, 292, 326, 384, 387, 417, 418, 452).
- Readings kept as printed, though they look odd: 169 »licteraium(!)« (damaged letter); 397 »Avignonn.«; »kastelan«
  without the háček throughout the summaries; 347 source note »1318.« with a damaged third digit read 1348.
- The text layer filed a line of 417 (PDF p. 559) among 415's footnotes; it was dropped there, and 417's text does
  not have it. Worth adding when 417's Cyrillic is read.
- The agents could not tell č from ć in a few summaries (tičuću, Baća, Nelipićem, garičkoj, garičkih, izvješćuje):
  chosen by the usual form.
- Texts with a note mark but no footnotes (above) not checked for XI.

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

**Vol. XI (2026-12-22).** `check_dates.py` now also reads quinquagesimo (1350), »XL, tercio«, »CCC.mo«, »XLVIto«,
»Mmo CCCmo«, »die XVIII, iunii«, »die penultimo«, »decima tercia« indictions, more feasts (Beheading of St John,
Demetrius, Gregory, Gall, Scholastica, Ladislaus, Vincent, Cecilia, Cosmas and Damian, Maurus, Vitus, Finding of
St Stephen), and »Datum feria …« (it used to take »Datum« as the weekday and give up: many VIII–X dates are now
read too, with no new differences). The splitter now stores a range by its first date and reads »29 oktobra«,
»9, oktobra«, »10- decembra«, »octobra«; it agrees with every hand override made for VIII–X.
Settled in `date_checks.csv`: 18 corrected, 10 confirmed, 9 doubtful; 23 overrides (5 of them splitter or OCR
faults: XI/19, 71, 125, 290, 422). 55 dates read by hand.
- **Five letters of Clement VI were a year off** (his years run from 19 May 1342): XI/101 → 1344, 126 → 1343,
  134 → 1346, 255 → 1345, 421 → 1350. Days or months corrected from the clause: 2, 65, 77, 84, 93, 137, 246, 356,
  397, 420, 443.
- **XI/31 is a charter of 1243**, not 1343: MCCXLIII in the text, Templars among the witnesses; the same peace as
  CDC IV no. 162 (Kekez 2011). Year style (Feb. 1243 or 1244) not settled.
- **Doubtful:** XI/34 (the text prints MCCCL tercio, 1353), 40 (units of the year missing; 1343 or 1344), 89
  (indiction XI against Zadar-style 1344), 193 (process dated 5 Feb. 1349 but reports an arrival on 16 Feb.), 216
  (octave of mid-Lent: 29 March or 5 April 1346), 343 (indiction XV in 1348), 452 (see below), 481 (regnal year 8 fits
  16 Dec. 1349).
- **From Porčić 2017** (newer edition for XI/9, 10, 282, 290, 292, 384, 387, 418, 452): XI/418 → September 1348
  (copied in the register under 23 Feb. 1349, XI/384). XI/9 and 10 stay under their Dubrovnik copies (2 Oct. 1342);
  the royal charters copied are of 10 Sept. 1340 and 30 Sept. 1341 (the CDC's »MCCCXL(II)« is its own addition).
  XI/452: doubtful (15 April is not in the text; Porčić: before 27 April 1350). XI/384, 387: the September letters
  name charters of 12 Oct. and 8 Dec. [1348] (Porčić: later final versions).
- **XI/417 is also in Porčić (no. 74, pp. 249–256)** but not yet taken: `porcic.py list` misses entries written
  »Diplomatički zbornik ХI 547–550« without a comma.
- XI/353: the second date (presentation in Zadar, March 1349) may be 1350 in the Zadar style.
- **Rest on the edition alone (16):** XI/5, 61, 110, 121, 200, 269, 309, 321, 329, 333, 334, 336, 348, 426,
  455, 475. Not read: the Cyrillic XI/417; XI/469 year lost.
- XI/18 and 20 share their wording (twins check) but are two acts: Louis's grant to the bishop of Zagreb
  (14 Dec. 1342) and his order to Ban Mikcs on the same matter (18 Dec.). No link kind fits; the check keeps
  showing the pair.

## Charter images
`data/manual/charter_images.csv`: `charter` = record of the cited DL number with the same date;
`source` = later document carrying the text; `probable` = not certain. Set `checked` after comparing
the image. Not yet searched: charters without a DL number.
Vol. X (2026-12-08): 55 charters with a DL number looked up in the browser, seven searches; 50 linked (53 rows).
Not matched: X/470 (DL 852 holds 13th-century charters: misprint?), X/236, 239, 241, 242 (the edition
puts the transcript of 18 April 1337 under DL 33583, the archive has X/238 there). Catalogue dates that
differ: X/27, 146, 155 (the text supports the edition), X/405 (the archive is right), X/319 (probable).
Vol. XI (2026-12-22): 73 charters with a DL number, all looked up in the browser one search at a time (8 first, the
other 65 at the user's request). 72 rows: 53 the charter itself, 15 a later transcript or copy (`source`), 4 `probable`.
Not found: XI/484 (DL 33740: none of its five records is of 1350). Numbers below 2000 have to be searched in the
»Reference code« field (`?query=JELZ%3D(1437)`), because a plain number is read as a year.
- Catalogue dates that the dating clause refutes (the edition's date kept): XI/50 (1 July for 1 June 1343), 179 (23 for
  22 September 1345, quindene counted inclusively), 222 (7 for 21 April 1346), 326 (25 for 3 December 1347: »22nd day
  before Christmas«), 390 (9 for 23 March 1349), 406 (5 June 1369 for 2 June 1349: Pentecost 1369 was 20 May).
- **XI/253, doubtful:** the archive dates the original (DL 33741, record 48725, same old signature) 18 November 1356, the
  edition 17 November 1346; Friday after St Martin fits both years, and the year on the image could not be read for
  certain. Flagged in `date_checks.csv`; »Nicolaus quondam banus« may settle it.
- **DL misprints in the edition (our inference):** XI/409 DL 35589 (a charter of 1449) is DL 33589, which holds a
  16th-century copy of the same report of 19 June 1349; XI/457 DL 35963 (a charter of 1443) is probably DL 33963,
  a charter of the Požega župan of about 30 April 1350 in the same suit as XI/469 (same old signature). Both `probable`.
- XI/469: the archive gives July 1350 without a day (the edition: 8 July, with a footnote).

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
Vol. XI (2026-12-22): 46 links from the summaries and texts (XI/79 and 364 doubtful: two charters of the same
day; XI/227 → 128 doubtful); XI/31 = CDC IV no. 162 (`same`). No earlier citation pointed into 1342–1350.
Sums for XI are left for the stage-3 reading, as for X.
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

### Blind second reading, Vol. XI (2026-12-23)
50 charters of Vol. XI (`second_reading.py prepare --volume 11`), read by a fresh agent from the Latin and
the source notes only (about 136k tokens). Agreement between two machine readings, **not** accuracy.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 48 | 1 | 1 |
| issuer | 47 | 3 | 0 |
| action | 40 | 10 | 0 |
| form | 48 | 2 | 0 |
| text rests on | 48 | 2 | 0 |
| archive | 47 | 1 | 2 |
| prices | 7 charters | 1 | 0 |

Summaries agreed in substance in 48 of 50; places named and links compared by eye.

Settled against the text:
- **Dubrovnik register copies of Serbian royal charters (rule, every volume).** Where the edition dates and places
  the entry by its registration in Dubrovnik, the record is the commune's copy: issuer Town or commune, form
  Transcript, act Debt or payment (the quittance underneath). XI/9, 10, 384, 387 and IX/249 changed to match X/97
  (settled in the Vol. X reading); IX/249 and X/97 also to Transcript. Where the edition dates them by the ruler's
  charter (XI/282, 290, 292: Prizren, Sopotnica), the issuer stays King or queen. XI/290's date stays 1 August 1347
  (the charter; the copy is of 28 August), as the edition and as 282 and 292.
- **Text rests on (rule, every volume):** a transcript or confirmation that survives only in a cartulary
  (»Prijepis kao i ova listina iz kodeksa: Liber privileg. …«) is read from the codex: `classify.py` now gives
  »From a manuscript book«. 19 charters moved from »Copy or transcript« (VIII/23, 180, 285, 330, 373, 409; IX/156,
  157; X/162, 179, 180, 189, 197, 349, 396; XI/181, 206, 237, 291).
- **Act:** protests before a chapter or a county court (XI/132, 368) to Dispute or settlement, as their twin XI/443;
  the Split synod judges' sentence (XI/97) to Dispute or settlement; Duke Stephen's protection of Borsmonostor
  (XI/463) to Privilege or permission.
- **Dates flagged doubtful** (`date_checks.csv`): XI/482 (Wednesday after Christmas »1350«: 29 December 1350, or
  30 December 1349 if the chapter of Požega began the year at Christmas; no other late-December charter of
  VIII–XI dated by Christmas); XI/380 (no year in the letter; 1348–1350 is the museum's dating).
- **Summaries and places:** XI/154 (Damian is son of Jacob called Batsa; John is the villein of Volcigna son of the
  late Peter de Sloradis), XI/380 (husband lord of »Curdig[ra]n«, damaged and unidentified; place added as
  doubtful). XI/432: the disputed village P[re]lacha added to the places.

Kept as they were (judgement calls): XI/62 (court leave to sell as a dispute), XI/133 (sale of a debt claim as a
payment, no price), XI/171 (royal restitution with a mandate for statute), XI/217 (inquest on the toll as possession),
XI/289 (Zrin given as a reward; the exchanges are the king's with Laurence and Oliver), XI/459 (restitution as
possession), XI/380 (a count's wife as a private person), XI/132 tradition and archive (original from Ferić's archive,
copied by Kukuljević: Original, Other, as IX/139, 182, 412), XI/250 and 287 archive (Ferić's archive: Other).

**Open**
- XI/482 and XI/380 dates (above). »Curdig[ra]n« and the »in Portis« of XI/380 not identified.
- X/166: the source note's signature says "a. 1321", the text 1335 (archive filing, not a date doubt).

### Blind second reading, Vol. XII (2026-12-24)
50 charters of Vol. XII (`second_reading.py prepare --volume 12`), read by a fresh agent from the Latin and
the source notes only (about 141k tokens). Agreement between two machine readings, **not** accuracy.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 37 | 5 | 8 |
| issuer | 47 | 3 | 0 |
| action | 37 | 13 | 0 |
| form | 47 | 3 | 0 |
| text rests on | 49 | 1 | 0 |
| archive | 48 | 2 | 0 |
| prices | 4 charters | 0 | 0 |

Summaries agreed in substance in 47 of 50; places named and links compared by eye. The eight dates the second reader
left empty have no year (or no date) in the text: »anno superius annotato« (154, 242), entries without a year (380, 447,
463), undated (450, 495), month only (287); ours follow the edition there.

Settled against the text:
- **Act of confirmations (fault of the Vol. XII reading, fixed for the whole volume).** 69 of XII's 79 confirmations and
  transcripts had the act »Confirmation or transcript« (VIII–XI give the underlying act). 41 set from our summaries
  (Privilege 23, Donation 8, Boundaries 8, Dispute 1, Sale 1); 28 stay where the inserted text is not printed or not
  described (1, 19, 20, 23, 28, 29, 95, 97, 133, 180, 221, 254, 296, 315 …). `volume-read` now says to check this.
- **Archive and tradition rules (`classify.py`, every volume).** »prijepisa kaptola zagrebačkog« / »listina kaptola
  zagrebačkoga« name the transcribing chapter, not the archive: 09-0083, 09-0343, 09-0353, 10-0410, 12-0246, 12-0281,
  12-0315 to Budapest (DL numbers), 10-0055 to Other (Turopolje). »Libri di Spalato« without a place are in Zadar (12-0380,
  12-0498); »notar. knjige spljetske u gubern. ark. u Zadru« is Zadar (11-0075, was Split). »Nalazi se u listini …« is a
  copy in another act: 12-0229 Copy or transcript (was Original).
- **Dates.** XII/32 corrected to 1 October 1351: the »sixth day of the said congregation« is counted from the Srijem
  congregation (Monday before Michaelmas, 26 Sept.), where the chapter's answer recorded in it was given, not from the
  Bač one (19 Sept.); the place (»in loco antedicto«) is therefore doubtful (project's own reading). XII/290 stays January
  1357 (the editor's footnote: indiction X and 23 December 1356 »nuper preteriti«; the text's 1358 is a slip). XII/482: the
  »sixth« pontifical year is a slip for the seventh (confirmed). XII/443 flagged: Lucius leaves the day blank, the
  edition's 5 August is unexplained.
- **Places of writing:** XII/102 »Datum in Crisyo« (Križevci) added; the date line has no place.
- **Summaries** corrected in both languages: XII/22 (Paul and Bartholomew give their third of Cherztheuecz; a third of
  Koruska instead if the sons-in-law are not moved), XII/165 (George resigns the archdeaconry of Pozauia in St Irenaeus of
  Srijem, not of Požega), XII/379 (the price is 24 marks **and** 24 dietae of land; note added to the price).

Kept as they were (judgement calls): term counting one day apart, XII/120 (14 May; the reader 13 May from the quindene of
St George) and XII/206 (18 Feb.; the reader counted the army's quindene from Epiphany, which the text does not say); XII/32
palatine as Ban or magnate; XII/165 Robert of Durazzo as Private persons (as 63); XII/166 the bishop as petitioner; acts of
102 (pledge: »facultas … cum eadem summa pecunie«), 154 (inquest as dispute), 250 (Tvrtko's answer as agreement), 287, 447
(summons over a debt), 450, 482; forms of 62 (Zadar's ratification of the Pag pact as Confirmation), 97 and 133.

**Open**
- XII/443's day; XII/32's place of writing.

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

## Vol. XI readings (2026-12-22, machine, unreviewed)
- 487 summaries (478 by six Sonnet agents; the nine Porčić 2017 charters XI/9, 10, 282, 290, 292, 384, 387, 418, 452
  by hand from his texts); 92 carry a doubt. The readers judged the editor's regest wrong, or to name what the text
  does not show, in 71: XI/2, 5, 12, 16, 17, 26, 33, 37, 40, 42, 48, 50, 61, 62, 72, 79, 99, 102, 103, 104, 109, 110,
  112, 114, 122, 142, 143, 144, 149, 154, 157, 158, 162, 167, 169, 190, 205, 209, 222, 242, 245, 275, 296, 309, 318
  (500 pounds, not 200), 331, 351, 356, 364, 381, 385, 397, 406, 411, 412, 413, 414, 416, 422, 435, 436, 439, 441,
  444, 447, 456, 463, 474, 476, 477, 481. Not reread against the Latin.
- Texts that show only the frame of a transcript or a fragment (the summary says so): XI/5, 99, 103, 104, 122,
  143, 144, 169, 216, 222, 227, 230, 235, 364, 381, 385, 413, 436, 439, 476, 481, 485. XI/417 (Cyrillic, OCR
  corrupt) has a partial summary and no places.
- Places: 1,000 mentions, 501 linked. 67 were linked as `doubtful` because the same spelling was identified in
  VIII–X; three such matches were left out (XI/55 Morouch, 287 Maroucha, 296 Moroth: Morović, Moravče or Marča).
  XI/16 *Thoplica* is a river and stays unlinked. 22 places added (Makarska, Trebinje, Bakar, Budva, Prizren,
  Risan, Belgrade, Golubac, Lokrum, Vlorë, Sorrento, Vivodina, Belec, Rijeka Dubrovačka, Bélakút, Bátmonostor,
  Marcaltő, Borsmonostor, Konavle, Zeta, Mačva, Vrana). Prizren, Vlorë, Konavle, Zeta and Mačva have coordinates
  entered by hand (the last three are areas). Dračevica, Sopotnica and Trepča are left unlinked (several places
  of the name). Doubtful: XI/84 *Tribuniensem* = Trebinje, 129 and 131 *Vmbla* = Rijeka Dubrovačka, 463 *Burs* =
  Borsmonostor, 240 *Belch* = Belec, 274 *Meduednica* = Medvedgrad, 419 *Dubicensis* = Dubica.
- Places of writing: 440 of 487 mapped; 32 set by hand in `issue_place_ids.csv` (Pag, Varaždin, Vrana, Modruš and
  others; XI/95 Kamarča, 204 Hrašćina, 314 Mitrovica, 34 »Pod Kalnikom« and 452 Valona doubtful); 17 unmapped
  (Četvrtak, Zabad, Brezovica, Topolovac, Sopotnica, Olvincz, Kolkatfeu, Damaš and others).
- Prices: 65 rows. Left out: XI/50 and 194 (an earlier pledge or purchase quoted), 71 (earlier purchase), 258
  (a will's terms for giving back earlier purchases), 328 (a court claim sold), 426 (a salt rate per hundred
  modi), 172 (30 »solidi« of unknown coin). XI/221 counts: a pledge of 28 marks turned into a sale for 58.
- Links: two new (XI/326 confirms VIII/243; XI/399 answers XI/396); the other cited documents matched were
  linked in stage 2, and the dated notarial instruments cited in Zadar texts are not entered (as in X).
- Categories: the act underneath given to 24 confirmations and transcripts; five forms corrected (XI/60, 179
  Confirmation; 235, 302, 445 Transcript). Supplications take the petitioner as issuer (XI/200 a cardinal,
  259 the queen's secretary); XI/481, a fragment, stays unclassified. `classify.py` rules widened (see the
  changelog); in VIII–X this moved VIII/350 and IX/108 to Zagreb and VIII/439, X/337, 357, 369 (Dubrovnik
  »Diversa notariae«) to »From a register«. 63 Vol. XI charters printed from editions alone have no archive.
- Halász–Miljan 2014 edits XI/91 (no. 7, p. 155) from the original: regest agrees, issuer added to the summary,
  cited. Its text is not taken as a newer edition yet (stage 2 work). Its study cites other XI charters
  (`cites.py` lists 17 candidates, many of them page-or-number ambiguities; not read).
- XI/280: the text has »com puti« (computi), a word split in the text; the price quote avoids it.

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

## Vol. X literature search, batch 17 (2026-12-15, 20 charters never searched, 14 sites)
- X/151: Minieri Riccio (ASPN 8, 1883, p. 19) has a grant of 4 May 1335 to Elena, »bana di Schiavonia«, of 200 ounces a
  year for life, paid in Venice by the Buonaccorsi; it is not in the CDC. Yver 1903 gives the same pension as 200
  florins and cites Reg. 1331: year and currency disagree, not reconciled. Yver's page number is not verified (chapter
  »La politique extérieure des Angevins«, n. 3). The Angevin registers were not seen.
- X/164: Tordus = Tordas (Fejér county) rests on Koszta 1998 after Győrffy; the charter names no county. Linked as
  doubtful. Anjou XIX leaves the chapter unnamed; Koszta and Smičiklas give Požega.
- X/166: Globochicha linked to Globočec is the project's own step from Strukić's valley and stream Globočica.
- X/180: the DF 252015 and 252027 transcripts each have three Hungaricana records of 2 December 1335 (30412–30414,
  30415–30417) that do not name the addressee (Pécs, Fehérvár or another chapter); only the Liber privilegiorum
  record (30420) is linked.
- `tkalcic1886`: title of Tkalčić's article in Rad JAZU 79 not verified (page header only).
- Hungaricana: X/150, 151, 153, 157, 160, 163, 173, 174, 175 have no DL/DF number and were not searched by date.
- Library logged »nothing« for X/157, 160, 163, 173, 174 without a specific search (Dalmatian or Serbian charters).
- Unread leads (snippets or downloads needing a yes): Sorin Forțiu, »Banissa (l.l.) – banica (l.cr.) – băneasă
  (l.r.)«, Restituiri bănățene 5 (2017) (X/151); Grga Novak in Mélanges Šišić (1929), p. 170 (X/151, snippet);
  Boronkai–Szovák 1995 (X/151, Scholar); Bónis–Balogh, Szentszéki regeszták no. 99 (X/162); Ladić 2012 »Last will:
  passport to heaven« (X/163); the thesis »Postanak plemenite općine Turopoljske« (apps.unizg.hr), Kaj 1984 p. 59 and
  Wippel 1963 (X/167); Frangepán oklevéltár I 61 (X/168); Građa SANU 14 (1964) p. 41 (X/175, uncertain); Kaj 2004
  p. 56, Herman 2013 and Škreblin's thesis on the Gradec elite (X/176); »Srednjovjekovni Ivanić – razvoj i prostorna
  organizacija« (Academia) and Cvekan 1979 (X/180).
- Downloads (user's yes, 2026-12-15): Josip Marijan, »Postanak plemenite općine Turopoljske« (2026) read: X/167
  Thernoch = Trnovec in Turopolje (PDF p. 19, n. 79); linked to the Turopolje area as doubtful, since the village was not
  found on OpenStreetMap. Forțiu 2017 (Restituiri bănățene 5, Biblioteca Digitală Arad) could not be downloaded: the
  server timed out (524) three times. Try again later.

## Vol. X literature search, batch 18 (2026-12-15, 20 charters never searched; first pass)
- X/181 (Benedict to the nuns »de Altaripa« at Zadar, printed under 1335): text and dating clause (»Datum Laterani, X
  kal. ian., anno primo«) equal VIII/59 (Benedict XI, 23 Dec 1303). Benedict XII lived at Avignon. Vidal no. 9424 takes it
  from Farlati V 95 only (among letters missing from the registers), so there is no independent witness for 1335.
  **Settled 2026-12-22: redated to 23 December 1303** (`document_overrides.csv`); the `same` link to VIII/59 is now certain.
  Flagged doubtful in `date_checks.csv` and linked to VIII/59 as `same` (doubtful). This is the project's own conclusion.
  The date is not changed. `build.py` now reports the pair as a double printing with two dates, which is expected.
- X/189: Hungaricana dates DF 252015 (30746) 24 April 1336, and the edition dates it 24 March. The Liber privilegiorum
  records of 24 March (30656/30657) are both catalogued as Fehérvár. Anjou XX no. 145 (Pécs, canon Nicholas of Ezek)
  agrees with the CDC; no. 144 is the Fehérvár parallel. The image link is marked probable.
- X/208: Hungaricana dates 30963 about 27 September; the dating clause gives 24 September. Link marked probable.
- X/214: Hungaricana gives the year only (30482). X/217: 31100 probable (another record of that day: 31099).
- Places linked this batch, after the literature (doubtful where marked): Scenth Martin (X/189, also X/180) =
  Prozorje after Heller 1980 (new place pl-1336, doubtful); Bliznafew (X/187) = upper Blizna by Velike Sesvete after
  Pavleš 2006 (pl-1337, doubtful); Wyuduor (X/210) = Pašijan; Bibanum (X/183) = Bibinje after Anzulović; Trecci (X/196)
  = Tršci by Galovac after Jakšić 2000 (pl-1338, doubtful; point is modern Galovac). Not acted on: Cerodol (X/183?,
  between Bokanjac and Diklo, Klarić 1935 p. 23), Raccha = Rača (X/203). Pisk 2011 reads Wyuduor as Novi Dvor, which
  disagrees with the Anjou indexes and Heller.
- X/199: »Oliver Gherchinich« is presumably Jovan Oliver Grčinić. This identification rests on Wikipedia only and is
  not recorded. X/215: a paper in Povijesni prilozi 33 (2007) quotes Peter Desse's will (Academia/Scribd snippet). The
  Hrčak file under the snippet's title (Marić–Šimić–Škegro, »Pop Tjehodrag i njegov natpis«) is on another subject and
  was deleted. The article that quotes it is not identified.
- Jakšić 2000 n. 20 cites »CD X 298« for Krševan de Vitaça selling to Daniel de Varicassis: a different charter, not
  checked.
- Unread leads: Ostojić 1966 (Hrčak, the Zadar nuns »de Alta ripa sive de Melta«, X/181); HBL »Lovro« (X/185, 217);
  »Dubrovčani u Kotoru
  tokom XIII i XIV veka« (ResearchGate, X/194); Pirivatrić 2013, »The Byzantine titles of Jovan Oliver«, ZRVI 50
  (RI-OPAC, X/199); Begonja 2021 and Ravančić on the Vitcor family (X/193). Pálosfalvi 2014 p. 68 names Bliznafő but not
  this charter. Vručina 2023, Bećir 2021 and Bećir 2022 (local) do not cite X/208 or X/195.
- Sites not yet searched (`searches.py known`): only X/181 is complete. Missing for most: books, fullview, archive,
  jstor. Google and the combined site query are missing for X/211 and 212. Scholar is missing for X/193–215 except 199.
  The combined site query is missing for X/194, 206, 208, 215. RI-OPAC was searched only by general terms.
- Later the same day (user's yes): downloaded and read Boglárka Weisz, »A királyketteje és az ispán harmada« (2013,
  REAL-MTAK). She places Szentmárton at Prozorje too (p. 368). Note 3208 led to Anjou XX no. 203 (p. 189): the same
  Pécs report dated 24 April 1336 (Wednesday, St George's day), from the 1486 and 1521 transcripts, while the edition's
  text (no. 145) has Palm Sunday, 24 March. X/189 is flagged doubtful in `date_checks.csv` and the date is not changed.
  The Hungaricana record 30746 is the April version, so the image link stays `probable` with that note. Not settled: whether the
  chapter reported twice, or which witness has the right date.

## Vol. X literature search, batch 18 completed (2026-12-15)
- Google (search, Books, Scholar) showed a CAPTCHA partway through and was stopped. Bing then showed a challenge too.
  The rest went through DuckDuckGo site and PDF searches, noted on each line. Hrčak's own search (robot check) and
  CORE (Cloudflare) were not used. The Hungaricana Library was down all afternoon (504, home page not loading), so
  X/183, 193, 194, 196, 203, 207 and 215 still need it (logged `blocked`). These are Dalmatian charters, which the
  Anjou volumes do not cover.
- X/189 (Szentmárton toll): Koszta 1998 (pp. 10, 34) says the king sent the mandate to three chapters (Požega, Pécs
  and Fehérvár), which inquired at different times but give the same tariff. He places Szentmárton at Vaska-Szentmárton
  on the Drava (Verőce county), not Prozorje. The Požega report he quotes calls it a possession »Zagrabie«, so the
  Prozorje link stays (doubtful) and the disagreement is noted on the place. Gulin 1983 (pp. 64–65) dates the three
  reports 24 March and 24 April 1336 and puts the Požega report on 24 April. **Lead (project's own, not acted on):**
  the April date in Anjou XX no. 203 might belong to the Požega report rather than a second Pécs report. This needs the
  1341 charter (DF 283555) or Anjou XX nos. 144, 145 and 203 read side by side. The date is not changed.
- X/211: Ivančan 1933 (p. 59) gives the bishop's court against the predialists at Čazma on 10 April 1336. Linking it to
  the letter transcribed in X/211 is the project's own step. Gulin 1983 (p. 64) says the *Požega* chapter also
  transcribed the 10 April letter (CD X 269), a separate transcript.
- X/217: Fermendžin 1892 and Eubel I (1913) both give 9 December (agrees with the correction already made).
- Leads read after the user's yes: Maliković 2007 (»Dubrovčani u Kotoru«, SCIndeks open access) and Ladić & Budeč 2007
  (»Stranci u Kotoru«, Academia.edu) have nothing on the X/194 seizure (files deleted). The Trogir canons article is
  Bećir 2021, already local: it does not mention the X/215 will. Bećir 2022 (thesis, local, pp. 64 n. 223, 81–82
  n. 291) has Petar Desse Petrova and his brother Ivan, kin »Gracia«. Taking them as the testator of X/215 and his
  brother is **the project's own identification** (Bećir does not cite the will); recorded in charter_literature.
  The thesis »Požeški kaptol: društveno-institucionalni razvoj …« (repozitorij.hrstud.unizg.hr, hrstud:2374, X/206)
  is behind a robot check: the user would have to save it to `sources/secondary/` by hand.
- Other leads not read:
  Historijski zbornik 23–24 (1970) p. 247 on the X/196 sale (snippet only, author not seen); Leber 2023 (JSTOR, Zadar
  women founders); Pirivatrić 2013 (X/199); Bodrožić 2022 (X/195, no preview).
- Checked and not citing these charters: Gulin 1988 (Čazma), Koszta 2007 (Požega canons, OCR), Karbić 2010 (another
  Leukus; file deleted), Babić 2010 (Casotti), Benyovsky 2003 (Trogir suburb), Hilje 1995 and Hilje (Zadar goldsmiths).

## Vol. X literature search, batch 19 (2026-12-15/16, 20 charters never searched, 14 sites)
X/218, 219, 221, 224, 225, 226, 227, 231, 232, 233, 236, 237, 238, 239, 241, 242, 245, 247, 248, 251: all 14 sites done.
- **X/232 redated to 18 March 1437.** Korać 2013 (pp. 62–63 n. 38, after Ančić) says Smičiklas misdated the will of
  Jelena, daughter of Ban Vuk Vukčić Hrvatinić and widow of Vuk Hranić, who lived at St Benedict's in Split from 1425.
  The text's indiction XV (twice) fits 1437, not 1337; the CDC footnote had "corrected" it to V. Stored as 1437
  (`document_overrides.csv`, `date_checks.csv` corrected); the date line stays as printed. Not checked against the
  original (State Archives in Zadar) or Ančić's article (»Prosopografske crtice o Hrvatinićima i Kosačama«, not read).
  X/232 now sits among the 1337 charters by number only.
- **X/238, newer edition (not yet used):** Anjou XXI no. 173 (pp. 96–98) prints both originals (DL 33 583/1 and /2)
  in Érszegi's reading, with variants. Taking it into `editions.csv`/`edition_texts` needs an OCR check of the page
  images, which are Hungaricana Library images: not downloaded.
- **X/189, extra data point (no change):** Anjou XXI no. 43 (for X/226) gives the chapter reports on the St Martin
  toll as Fehérvár 24 March 1336 and Požega 24 April 1336; Pécs is not mentioned.
- **X/233 (and X/223) Aryauicha = Orljavica, doubtful, the project's own identification.** Linked to new place
  pl-1340 (Srednji Lipovac, area, doubtful) after Salopek Bogavčić 2022 (pp. 242–243: the Čeh family's Orljavica,
  held by Aladar from 1277). Engel puts Orjavica at Gornji Lipovac, Katić 2020 and Milčić 2014 at Srednji Lipovac.
  Several estates of this name lay along the Orljava. Anjou XXI calls the claimant Nicholas son of Aladar *of Forrou*;
  whether he is of the Čeh kin is not settled.
- X/219: Varaždinske Toplice located (pl-1339) after Adamček 1980; Petrić 2010 and Vručina 2023 cite the 1336 market.
- X/245: Rački 1872 (Rad 18, 228) has an extract under 1335 from the same Makušev page; it is the grant (X/151), not
  this payment. Recorded under X/151; no date doubt for X/245.
- X/247: Novak 1954 says Abbot Radoš resigned (»zahvalio«); Bracanović 2019 says he was deposed. Both recorded.
- X/251: Škunca 2007 nos. 43–44 (the brief, and the archbishop's absolution of 38 nuns on 3 August 1337) recorded.
- Searches: Hrčak's own search and CORE showed bot checks and were not used; Hrčak was searched through DuckDuckGo site
  searches, ResearchGate through a Google site search. Internet Archive full text gives 0 for OR queries, so only
  single-phrase searches (X/224, 245) count as real there.
- **Leads not read:**
  - Laszowski, »Tri sajamska privilegija XIV vieka«, VZA 1 (1899), 194–197 (X/219).
  - Fejér VIII/4 86 (older edition of X/226, snippet).
  - Budak, *Gradovi Varaždinske županije*, 51–52 (cited by Petrić).
  - Bösendorfer, *Crtice iz slavonske povijesti* p. 75 (local, OCR): forms of Orljavica 1275–1470 (X/233).
  - Academia.edu: »Trgovci i njihovi odnosi sa zadarskim crkvenim …« (X/221) and »Štovanje sv. Ludovika Tuluškog u
    anžuvinskom Zadru« (Clares 1371, X/251); not opened.
  - Magdić 1900 (regests of Bartoli's copies, Vjestnik zemaljskog arkiva 2, 25) and Margetić on donations (X/237).
  - Galović, a diploma thesis on darhiv (possibly Krk, X/237).
  - Karbić 2019 (the Šubići's cult, FS Koszta; X/224).
  - Cepetić Rogić 2018 (roads of the episcopal estates; X/226).
  - Kurtović, *Veliki vojvoda bosanski Sandalj Hranić* (X/232).
  - *Spisi zadarskih bilježnika* II (1969), index p. 303 (Piloso family; X/248).
- Downloaded and kept: Petrić 2010, Korać 2013, Bracanović 2019 (Hrčak). Downloaded and checked, not citing these
  charters: Lovrić–Berdica 2012 (hrcak142090), Petrić 2009 (deleted). hrcak101361 (»Opisi međa … između Lonje i
  Glogovnice«) has no text layer and was not read.
- `charter_images.csv`: two batch rows (X/233, 238) duplicated earlier rows and were merged.
- Pre-existing, not touched: `charter_literature.csv` has two rows for X/189 with key `anjou20`.
- **Follow-up (2026-12-16, after the user's yes): Jakubovich & Pais 1929 downloaded from REAL-EOD and used.**
  No. XXXI (pp. 149–153) prints the Čazma report (X/239) with the ban's mandate inserted (X/236), from the Zagreb
  transcript DL 33 582. It is now the text of both charters (`editions.csv`, `edition_texts/cdc-10-0236.txt` and
  `-0239.txt`). I transcribed it from the page images; a Tesseract reading differs only where it misread long s.
  Readings differing from the CDC are in `editions.csv`, e.g. *Deseu filio Thome* (CDC *Deseń*), *Raquicie*,
  *Cerasij*, *in diget [!]*. The long s is given as s and the editors' line marks are left out. The summary hashes
  were refreshed (the summaries still fit).
  The date checker reads the new year form »M°CCC°XXXmo Septimo« in X/236 as 1330 and so counts it as differing
  (vol. X: 21). It was checked by hand: the Saturday before Judica 1337 is 5 April, as stored (`date_checks.csv`
  confirmed).
- **Batch 18 Library retry (2026-12-16):** the Hungaricana Library works again. X/183, 193, 194, 196, 203, 207 and 215
  were searched there and nothing was found (only 13th-century Zadar acts and Anjou XLIII–XLIV of 1359–60). All seven
  now have all 14 sites.

## Vol. X literature search, batch 20 (2026-12-21, 20 charters never searched, 14 sites)
X/252, 253, 254, 256, 257, 258, 259–264, 265, 266, 267, 269, 271, 272–274: all 14 sites done. The Internet Archive
full-text search first seemed to hang; on the retry the same day it answered after about a minute (wait, do not reload).
- **X/266, year doubtful (not changed).** The CDC and Tkalčić (MHEZ II 32) print MCCCXXXVII; Anjou XXI no. 524 prints
  »a. d. MoCCCo [VII]«, as if the copy in the Liber statutorum (DF 291 740) lacked part of the year. Not checked on
  the manuscript.
- **X/272–274, date confirmed.** Bogović 1983 (HBL, »Bernard«) dates the three letters 7 January 1337; Benedict XII's
  third year (from the coronation, 8 January 1335) gives 7 January 1338, as do Bogović 1988, Bogović 2015 and
  Bolonić 1973.
- **X/252, Bunaliza = Bolica? (the project's own inference).** Marin is »quondam Domagne de Bunaliza«, brother of
  Bishop Sergius; Živković 2012 calls the bishop Sergije Bolica, and a genealogy on Academia.edu calls him son of
  Domanja Bolica (paid download; not used). The summary is not changed.
- **X/265, Peturkegoricha located approximately (doubtful, own conclusion):** linked to Koprivnički Bregi (pl-1326)
  after Heller 1978, 180 and Lončarić 2003, 312–313 (Rechicha = stream at Reka west of Koprivnica). Zygeth is not
  identified (Pavleš 2014 has a Siget east of Koprivnica, without certainty).
- **X/254, Hungaricana:** the Liber privilegiorum record (31656) is dated 1 July 1337, the dating clause 12 July;
  linked as probable.
- **X/258:** not in Anjou XXI; nothing found outside the CDC.
- **Read after the downloads were approved (2026-12-21):** Krstić 2016 (X/265: the absent Nicholas is Nicholas son of
  Paul Bánffy, perhaps the first Hungarian castellan of Golubac; its PDF uses a shifted Cyrillic font, decoded by
  adding 0x1F5 to the code points; digits are lost, so the note number is not recorded), Živković 2011 (X/252),
  A. Vidas 2015 (Brač leases, p. 5). Paunović 2023 has nothing on 1337 (only the 1328 appointment of Sergije Bolica).
- **J. Vidas 2021 thesis not downloaded:** repozitorij.unizd.hr (Dabar) answers with a »Confirm you're not a robot«
  check, which is not to be got round. The user can download it by hand
  (https://repozitorij.unizd.hr/object/unizd:6916).
- **Leads not read:**
  - J. J. Martinović, Crkvene prilike u Kotoru (2003) and »Papinski interdikt i ekskomunikacija Kotorana« (2009);
    L. Blehova Čelebić, Hrišćanstvo u Boki (2006), 47–50 (cited by Živković for X/252).
  - Anna Vidas, »Postira, Mirje i Lovrečina u svjetlu novih arheoloških istraživanja« (Academia.edu), and J. Vidas,
    Mjesni govori Dola, Postira i Škripa (thesis, Zadar, 2021): both say Postira is first recorded in 1337.
  - L. Katić, »Reambulacija dobara splitskog nadbiskupa 1397. godine«, Starohrvatska prosvjeta (1956) (X/259–264).
  - I. K. Tkalčić, »Odpor i buna radi desetine u biskupiji zagrebačkoj u XIV. vieku«, Rad JAZU 49 (1879) (X/269).
  - Bogović–Frković, »Povijest redovništva u Senju i okolici«, Senjski zbornik 48 (2021) (X/272–274).

## Vol. X literature search, batch 21 (2026-12-21, 20 charters never searched, 14 sites)
X/275, 276, 278, 279, 280, 285, 287, 290, 297, 300, 303, 304, 305, 306, 307, 312, 318, 319, 320, 323. Hrčak answered with
a robot check (not got round; user task 6); the Internet Archive's full-text search answered only for single words
after about a minute (18 charters `blocked`).
- **X/275, date corrected (30 → 29 January 1338).** Dated feria quinta proxima ante festum purificacionis 1338; the
  Purification fell on a Monday in 1338, so the Thursday before is 29 January (project's computation; the Zagreb
  chapter counted from 1 January). `check_dates.py` checked only the year; about 80 Vol. X date lines with feria or
  feast days are in the same position.
- **X/319, Hungaricana date unsupported:** the catalogue (record 33108) gives 9 May 1339; the letter is dated on the
  quindene of Easter, 11 April, as the edition and Anjou XXIII no. 175. The Bosnian chapter's transcript is of 13 May
  (X/324, Anjou XXIII no. 280).
- **X/297, Bećir 2021's reading differs from the text:** he makes John son of Peter Castrafoci and Gaudius Stojše the
  bishop's proctors; the charter calls them the commune's syndics and proctors, who accused the bishop. Both recorded.
- **X/280, own identification:** the persons are taken to be of the Peter de Sloradis branch after Begonja 2017, 260,
  who does not cite the charter.
- **X/323:** the original survives (Academy archive III.114, DF 230 363; Anjou XXIII no. 271); the edition printed the
  Liber statutorum copy. The text has not been compared with the original.
- **X/312:** Anjou XXII no. 599 gives the place of issue as Tapolca; not compared with the place stored.
- **Škreblin 2024:** downloaded and read; it cites the 1339 compromise (X/321) from Tkalčić, not X/323. Its volume's
  editors and place are not yet in `literature.csv`.
- **Nikolić, Naš jezik 34:** Google Books gives both 2001 and 2003 for the volume; the year is not verified.
- **Leads not read:**
  - A regest with the Latin text in *Acta historica* (2007), p. 25 (Google Books snippet) (X/276): not identified.
  - Hrvoje Kekez, »Cistercians and Nobility in Medieval Croatia: The Babonići Family and the Monasteries of Topusko
    (Toplica) and Kostanjevica«, Cîteaux 61 (2010), 257–277 (X/278; it may stop before 1338).
  - T. Popić and A. Bećir, »Najstariji sačuvani sveščić srednjovjekovnih zapisnika komunalnih vijeća grada Trogira«,
    Povijesni prilozi (2020) (X/297, 318?).
  - The Anjou XXII p. 137 note cites É. B. Halász, *Szlavón* … no. 69 (X/287) — not identified in `literature.csv`.

## Literature found in local copies (2026-12-21)
Copied to `sources/secondary/` (local only); none is cited yet and none was read against charters.
- `nekic2015_thesis`: Antun Nekić, *Oligarchs, King and Local Society: Medieval Slavonia 1301–1343* (MA thesis, CEU,
  2015), 98 pp. This is the thesis wanted for X/308 and X/351 (batch 6, above); still to be read for them.
- `karbic2000`: Damir Karbić, *The Šubići of Bribir: An Example of the Croatian Noble Kindred* (PhD, CEU, 2000). Cites
  85 different CDC VIII–X charters (»CD 8/9/10, doc. N«; count from the text layer).
- `benyovsky2009`: Irena Benyovsky Latin, *Srednjovjekovni Trogir: prostor i društvo* (Zagreb: HIP, 2009). 44 citations
  of CD VIII–X.
- `stipisic_samsalovic1959`: J. Stipišić and M. Šamšalović, »Isprave u Arhivu Jugoslavenske akademije (Inventar)«,
  Zbornik Historijskog instituta JAZU 2 (1959), 289–379: every Academy-archive charter to 1437, with signature, CD
  reference or a regest of the unpublished ones. Scans (TIF) OCR'd here into one PDF; the OCR is unchecked (machine
  readings of signatures such as »D-III-44« vary: »D-1H-43«, »D-ITI-50«). `pdfgrep.py` finds at least 124 different CD VIII–X references in
  it (31 VIII, 44 IX, 49 X; OCR misreadings not counted). The journal title and volume are from the
  file name and the first page, not checked against a catalogue.
- Not copied, useful later (see the diary of the same day for the full list): the Stipišić–Šamšalović 1967 edition of
  CDC I (scanned pages), Niermeyer's *Mediae Latinitatis Lexicon Minus* and the *Oxford Latin Dictionary* (scanned
  pages), Engel, *The Realm of St Stephen*, Gulin 1998, Ostojić III, Lakić 2001, and others.

## Vol. X literature search, batch 22 (2026-12-21, 21 charters never searched, 14 sites)
X/326, 327, 328, 330, 332, 333, 335, 338, 342, 344, 347, 355, 357, 362, 365, 368, 369, 370, 371, 372, 373. 302 log
entries (31 found, 13 blocked). Nothing beyond the CDC for X/338, 344, 355, 365. CORE, Dabar and repozitorij.unizg.hr
showed robot checks (Jerković thesis → user task 7); the Internet Archive's full-text search did not finish for
X/333, 368, 369, 371–373 (`blocked`).
- **X/362, three acts under one number (project's reading):** the text joins Bishop Ladislaus's decree of 15 August
  1339 (Anjou XXIII no. 495) and two acts of 9 February 1340 (Anjou XXIV nos. 72–73). The CDC dates the whole to 1339.
  To be split or dated per part; not changed.
- **X/326, page reference:** Anjou XXIII no. 310 cites Smičiklas X 465–466, but the CDC text starts on p. 463.
- **X/328, name form:** CDC *Manucich*, Novak 1954 (113 n. 31) »Mamucić«. Not checked on the scan.
- **X/335, places (Seletković 2018 after Ćuk, not the project's):** Nyuna = Nevna (Levanjska Varoš), Zelyche = Selci
  Đakovački, Surusnicha/Sunisnicha = Svržnica, Kendrewpaka = Kindrovo. The place mentions are still unidentified;
  to be linked with `gazetteer.py`, marked as Seletković's identifications.
- **X/371–373, date:** Anjou XXIV nos. 100–102 date all three letters 29 February 1340 (II kal. Mart., 1340 a leap
  year) and note the CDC's 28 February. This agrees with the project's date. Hungaricana DF 291783 has the three
  register entries (records 33672–33674), matched by folio.
- **X/368:** the 1959 Academy inventory (no. 467, OCR reading) calls the original »Or. mancum« (damaged); signature
  D-III-155. The OCR of the inventory is unchecked.
- **Bibliography to check:** `jelic1898` (series »n.s. 3« not on the PDF itself); `anjou_supp2` (URL only the REAL
  home page); `lucic1979` (cited by Brković 1991 and Bećir 2022, not seen); `markovic_ratac` (journal and year from a
  Google Books snippet, volume not known; text read on Academia.edu, PDF not downloaded); `novak1954` page numbers
  from the Hrčak PDF.
- **Leads not read:** Marko Jerković, *Djelovanje Zagrebačkog kaptola i njegovi kanonici u 14. stoljeću* (doctoral
  thesis, Zagreb, Hrvatski studiji) (X/326, 362; user task 7); Klaić, *Poviest Bosne* (1882), p. 44 on Benedict XII's
  letter to Ban Stephen (X/371; MDZ snippet only); Anjou L (1366) p. 17, Louis's confirmation for X/335; Anjou XXIII
  nos. 533 and 637 (further decrees of Bishop Ladislaus, October 1339; X/326, 362); Vručina 2023; Pop 2019
  (Philobiblon, PDF not readable in the browser); Jelaš 2018 thesis on the Franciscans (darhiv); Korođski thesis
  (hrstud:4792); Grlić 2021 thesis (zir.nsk.hr); Pintač 2018; »Mechanisms of Immovable Property Transfer … Zadar«
  (Academia.edu 9961131) (X/332, 370).

## Vol. X literature search, batch 23 (2026-12-21, 20 charters never searched, 15 sites)
X/374, 377, 380, 381, 383, 386, 387, 388, 389, 391, 392, 393, 396, 397, 398, 400, 401, 402, 403, 405. Internet Archive
full-text search answered with an error (`blocked` for all 20). Nothing beyond the CDC for X/383 and 388.
- **X/396, date (doubtful, not changed):** the fragment has no dating clause; Piti (Anjou XXIV nos. 501–502) dates the
  king's order and the Székesfehérvár report after 21 August 1340, not 26 June. The project's own support: Anthony,
  provost of Hay, named in it, is the royal man of the tithe orders of 27 August (X/401–403). The CDC's source note says
  the text comes from Charles I's confirmation of 1341 (Liber privilegiorum, fol. 80); not checked.
- **Hungaricana, one record for several charters:** DF 283555 has one record for 16 August 1340 (X/397, 398) and one
  for 27 August 1340 (X/401–403); linked as `probable`. No record found for X/374 (1 March) or X/396.
- **X/386, places (Piti's, not the project's):** Anjou XXIII index (Hungaricana Library, index p. 380, read in the search
  snippet only): Dersfolua, part of Ebres, »ma Drzevce« (Croatia); Fenekfolua lay within Ebres. Place mentions still
  unidentified; to check the index page and link with `gazetteer.py`.
- **X/387, 389, closing of the Trogir council:** Bećir 2022 holds the statute's father-and-grandfather rule (dated 1322)
  to be later than 1340; Janeković Römer 2019 follows the statute. Recorded as the authors' views.
- **Bibliography to check:** `lucic1969` volume (»21–22 (1968–1969), printed 1971«) and last page (343) from the PDF,
  not from a catalogue.
- **Downloaded after the user's yes (2026-12-21) and cited:** Batelja 2012 (X/381), Karbić 2008 and Birin 2009 (X/393;
  Birin cites the act as »dok. 398«, a slip for 393). The Korođski thesis (Brkanić 2026, hrstud:4792, X/386) showed a robot check;
  the user saved it by hand (task 8 done) and it is cited for X/386 (it does not cite X/335). `birin2009`: volume year and page range from the PDF and the Pilar file name, not from a catalogue.
- **Leads not read:** Tkalčić 1879, »Odpor i buna radi desetine u biskupiji zagrebačkoj u XIV. vieku«, Rad JAZU 49,
  165–230 (the predials' revolt, X/374, 396–403); Margetić 1983 on the tithe; Lucio, *Memorie istoriche di Tragurio*
  (1674, full view) pp. 227–228 (X/387, 389); Wertner, »A Garaiak«, Századok 1897, 913 (X/386); »Towns and Cities of
  the Croatian Middle Ages« (Scribd) on Lampre Menčetić (X/383); Antoljak 1984 on a Zadar house of 1340 (probably not
  X/388).
- **Related act:** Gyárfás, *A Jász-kunok története* III (1883), no. 24, p. 480 (MDZ) prints a judgment of the same
  Požega judges Pytuuch and Ivan of 8 June 1340, not in the CDC as far as seen (X/392 is of 15 June).

## Vol. X literature search, batch 24 (2026-12-21, 20 charters never searched, 15 sites)
X/407, 409, 412, 416, 417, 423, 424, 427, 432, 436, 438, 439, 440, 441, 442, 446, 447, 448, 449, 450. Google showed a
robot check during the repository searches; Bing showed a challenge and DuckDuckGo ignored the search words, so
`repositories` (X/440–450), `fullview` (all but X/427, 440, 448), `ceeol` and `researchgate` (all 20, grouped through
Google) are logged `blocked`, and so is `archive` (the full-text search never answers). Dabar's own search also showed a
robot check (user task 10). Nothing beyond the CDC was found for X/407, 409, 416, 417, 436, 446 (beyond Anjou XXV) or 450.
- **X/427, newer edition:** Lučić 1977 (Arhivski vjesnik 19–20) no. 18 replaces the CDC text
  (`edition_texts/cdc-10-0427.txt`, OCR-checked). *Presbitero Andrea de Serena* (Lučić) against the CDC's reading is not
  settled (in `editions.csv`). Ostro brdo / *Podostreberdo* is not located (Lučić 1974, n. 81; Skok 1926, 69); linking it
  to a modern place is left open.
- **X/447, original or transcript? (flagged, not changed):** the CDC calls it an original (NRA fasc. 516 no. 7, seal on
  silk). Anjou XXV no. 540 and Hungaricana (DL 33367) give it only in the Čazma chapter's transcript of 22 July 1342,
  inside a letter of 10 May 1423 of Elias son of Mikech, comes terrestris of Rovišće (NRA 561.7). To check on the DL image.
- **X/424, original or copy? (flagged, not changed):** the CDC says a copy (Zagreb archdiocese, Donationalia VII 13) with
  the seal lost; Hungaricana (DF 252347) calls it an original with a hanging seal. Anjou XXV no. 106 dates it 9 February
  (the CDC's heading says 10 February, its date field 9).
- **X/448, the transcript:** the CDC names the Buda chapter's transcript without a date; Zsigmondkori oklevéltár VII
  no. 176 dates it 12 March 1419 (Reminiscere). Anjou XXV no. 575 names the Požega chapter; that looks like a slip in
  the regest (the project's reading).
- **X/387, 389, 438: newer edition and X/438 redated (the editors' conclusion):** Popić & Bećir 2022, *Acta et
  reformationes consiliorum civitatis Tragurii* (downloaded at the user's yes), docs. 48–50, edit the three Great Council
  decisions from Lučić's copy (OIL vol. 542); their texts replace the CDC's (`edition_texts/`, OCR-checked; one Cyrillic
  »е« in the PDF text layer replaced). Doc. 50 n. 253: X/438 is of **15 May 1342**, not 1341 (indiction X; Count
  Nicholas Barbadico first named 26 May 1342, Marco Celso last 16 January 1342). Stored date changed
  (`document_overrides.csv`, date note `corrected`); the printed date line is kept. Benyovsky 2021 (after Cappellari)
  has Barbarigo count from 1341, possibly from this act's printed year: not followed. X/389: the edition gives the vote as
  34 to 32 (CDC 24); the summary now follows it. The project has no second witness for the count's dates in Vol. X.
- **X/446:** the Hungaricana record (DF 230375) is filed under the date of the ban's mandate of 12 April that the
  chapter's report of 9 July transcribes; linked as `charter`.
- **Places to link with `gazetteer.py` (the authors' identifications):** Kemnechniche = Kamešnica by Kalnik (Heller
  1978, 111), Iwanchinch = Ivančec (Heller 1977, 63) (X/424); Alsowkamaricha = Komorica and Felsewkaproncha = Koprivnica
  near Pleternica (Csánki II 413) (X/440, 448); Kamenica = Šimljana, Garić = Grić grad (Petković 2006, 246) (X/449);
  Gorica, Podvršje, Bubnjani (Dokoza 2015, 99) (X/423).
- **Downloaded at the user's yes (2026-12-21) and cited:** Popić & Bećir 2022 (edition and introduction; X/387, 389,
  438), Nikolić Jakus 2026 (X/442; cites it as »CD 8, doc. 442«, a slip), Begović 2023 (X/449; follows Petković), Giamboni
  2025 thesis (X/442: the original is St Mary's parchment 120; she says »golden ducats« where the act has pounds),
  Maléth 2020 (X/432; the book is of 2020, not 2025). Ribi 2020 read: nothing on X/448. Rilović 2026 (local) also lists
  X/442 in its tables.
- **X/432, register folio (flagged):** Maléth gives Reg. Vat. 129, fol. 120r–120v (after letter 282); the Hungaricana
  record gives fols. 219v–220v. Not checked on the image.
- **Leads not read:** Giamboni, »The Many Lives of Pelegrina de Saladino«, in *Medieval Work, Worship, and Power*
  (Routledge, 2025), 214 (X/442); Keil 2011, *Besitz, Geschäft und Frauenrechte*; C. Tóth & Ternovácz, »Káptalanok…«
  (Academia 49043407; X/432); Academia 44371878, »Razvoj i prostorna organizacija srednjovjekovnih posjeda…« (X/424);
  Cvekan, *Franjevci u Ivaniću*, and »Kloštar prije Kloštra« (Academia 144491798) (X/416); Cremošnik 1939, *Notarske
  listine sa Lastova* (X/427, persons); *Bullettino di archeologia e storia dalmata*, p. 55, no preview (X/407, 409).
- **Downloaded (allowed sites) and cited:** Andrić 2010, Fabijanec 1999, Petković 2006, Szeberényi 2012 (Croatian
  version) from Hrčak; Koszta 2007 and Szeberényi 2012 from Szeged. Read and not relevant: Miljan 2017 (Franciscans in
  Zadar), the Sošice/Đurđevac article (VAMZ 2021). Dokoza 2015 was downloaded again from Hrčak (already cited).
- **Bibliography to check:** `skok1926` volume and pages come from the SANU repository record; `szeberenyi2012b` page
  references are from OCR of the Hrčak PDF.

## Vol. X literature search, batch 25 (2026-12-22, the last 15 charters never searched, 15 sites)
- **X/470, archive number (flagged):** Anjou-oklt. XXVI no. 161 and the Hungaricana database give the original as
  DL 35851 (Kukuljević collection, Q 342, record 35326); the CDC prints »M. O. D. L. no. 852«, perhaps an old
  Kukuljević number. The document table still holds 852 (no override exists for DL numbers); the image link uses 35851.
- **X/470, place:** Raphanoch linked to Marija Bistrica (pl-1341, new) as `doubtful` after Heller 1980b, 10, 85; the
  boundaries along the Bistrica fit; the Anjou index puts it only in Zagreb county; the CDC index gives »Rafanovac«.
  Novak 2011 calls the castle people »bistrički« and identifies the oath-helper Cretlin with Irethlen of Moravče.
- **X/451, place and inner date (flagged):** the act is »actum Lissi apud ripam maris« (Vis), as Novak 1954 says;
  the CDC heading »Na Hvaru« and the stored issue place (Hvar, pl-0018) are where the copy was made. Not changed. The
  text also has »MCCCLXVIIII° die VIIII° mensis matii« (9 May 1369) before Rapr's subscription, later than the copy of
  16 October 1368: to read on the scan (`page.py`) before the date note is trusted.
- **X/464:** Anjou-oklt. XXVI gives the old signature as NRA 1558. 40; the CDC and the Hungaricana database read
  1508. 40 (likely a misprint in Anjou). The theft is dated there to 24 September [1341], at the market of Morowch.
- **X/463:** Fejér VIII/7 no. 265 prints the companion letter to the people of Dubrovnik, not the letter to Elias;
  the CDC's date note (18 February) was not checked against it.
- **X/472:** issued »in Riucha« (Anjou: Rojcsa); Heller (Comitatus Crisiensis) puts Ryucha at Rovišće, so the CDC's
  »U Rovištu« stands.
- **Downloaded (Hrčak, allowed):** Novak 1954 (cited, X/451); Čizmin & Begić 2023 on the abbesses of St Mary, Zadar
  (read, nothing on the 1341 vicars of X/453).
- **Leads not read:** G. Novak, *Vis* I (1961), 84 (Pomirje 1341, snippet; X/451); Mályusz, »A szlavóniai és horvátországi
  középkori pálos kolostorok oklevelei…«, *Levéltári Közlemények* 9 (1931), 284–315, and Bogdán, *Magyar földmértékek*
  (1978), 333 nn. 573, 578, both cite DL 35185 (X/472, the land of 6 dieta); CEEOL document 355085 »Važnost za
  srednjovjekovnu hrvatsku povijest« (grouped query, charter unknown); Hrčak 246320, »Promišljanje o rodovima Lukari u
  Splitu…« (X/473, Dessa's family).
- **Bibliography:** `piti2007` and `anjou26` are the same book (Anjou XXVI), each used once; to merge.


## Vol. X: retry of the blocked searches (2026-12-22)
- **Search method (fixed):** Google returns nothing for `site:X (A B) OR (C D)` when one group has no hits, and
  RI-OPAC has no OR at all (quick search and query form). The 2026-12-21 combined queries for CEEOL and ResearchGate
  (X/326–373, 21 charters) were run again with single names; 14 of them have only common names and were not
  searched separately (logged so). The RI-OPAC batch logged »4 grouped queries: 0 matches« (X/407–450) was searched
  again with subject words. `searches.py` now gives these sites single names (see CHANGELOG).
- **X/190, 198, 200, 201, fourth culprit:** the Latin has »Gergus(!) filius Alexandri« (X/198 also »Gegus(!)«).
  Our summaries say George; the CDC regest (»Grgu«) and Gulin 1983, 64, read Gregory (Hung. Gergely). X/397 has
  »Georgius filius Alexandri«. Not changed: to decide which name the form stands for.
- **X/079:** Petrović 2021, 140 n. 702, cites this act for a border dispute between Split and Trogir; it concerns
  Trogir and Šibenik.
- **Leads not read:** Cepetić Rogić 2018, roads of the episcopal estates of Dubrava, Ivanić and Čazma (JSTOR,
  paywalled; X/190, 197, 198, 200, 201); Pisk 2015, »Pauline monasteries in medieval Croatia … Garić«, *Annales
  Universitatis Apulensis* 19 (X/076); `pisk2011b` on the Garić monastery's privileges, already in the bibliography
  but not checked for X/076; Babić 2012, 16th-century description of Trogir (Bosiljina = Marina; X/407, 409).
- **X/321, date in the literature:** Kampuš 1993, 9 n. 46, dates the settlement between the Zagreb chapter and Gradec
  (CD X 456) to September 1339; the edition has 28 April 1339 and voivode Thomas confirmed it on 11 May 1339 (X/323).
  Probably Kampuš's slip; not changed (MCZ I, 151–152 not checked).
- **Read since (2026-12-22):** `pisk2011b` (Hrčak) cites X/076 (CD 10, 117) and X/419 (CD 10, 592) for the roads to
  the Garić monastery, p. 154 n. 25: cited. Kampuš 1993 and Novak 2008 (Hrčak) cited for X/278, 321, 323, 353.
- **X/187, date in the literature:** Halász 2009, 54 n. 121, cites the chapter's charter for Andrew son of Nicholas,
  Ban Mikac's protonotary, as »14. veljače 1336«; the edition has 24 February (our date 25 February). Not changed.
- **X/467, date in the literature:** Halász 2009, 58 n. 148, cites it as Mikac's charter of »13. travnja 1342«; the edition
  has 12 March 1342. Not checked with `volume-dates`; not changed.
- **Halász 2009, OCR:** the PDF's text layer is unusable (shifted font codes), so it was read by OCR. Pages and dates
  were checked on the page images only for nn. 121 and 143–150; other note numbers are not given in the citations.
  Her p. 58 n. 150 cites »CD 10, dok. 120« for a charter of Nicholas Hahót of 1353: a slip, not used for X/120.
- **Radovan 1978:** »CD, X, 55« (p. 50 of the OCR, Kosnica in 1333) falls inside the Zagreb tithe register X/034, whose
  text as we have it does not name Kosnica. Not cited; the reference is unresolved.
- **More leads not read:** Škreblin 2024, »Difficult Neighbours in Late Medieval Zagreb« (Academia; X/062, 064);
  Maléth 2019, the ambassadors of Charles I in the curia (X/111, Donch); Harris 2006, *Dubrovnik: a history* (X/108);
  Isailović 2026, »Bosnia« (X/029); Halász 2017, »Generalis congregatiók Szlavóniában« (Történelmi Szemle 59), cited
  by Nekić 2021, likely useful for the ban's assemblies (X/235 and others); Romhányi 2019 (tithe registers, X/034,
  035, 314) and Chłopocka 1970 (Gaillard de Carceribus, X/314) from RI-OPAC. The darhiv leads for X/441–442 were read
  (the user's yes): Novosel 2018 is on 17th-century Zadar (nothing for Vol. X); the second thesis is Begonja 2017, not
  Benyovsky, already local and already cited for X/441; nothing in it for X/442. Begonja's »CD 10, str. 467, isp. 229«
  is X/329, and her »CD 10« for isp. 79 and 136 (1350) is another volume.
- **Scholar:** a robot check stopped the retry after about 95 queries; 11 charters still blocked (todo 11).
- **Halász 2009, appendices (read after the scan check was extended):** her list of the bans' charters gives X/467 as
  12 March 1342 (as the edition) and X/468 as 13 April 1342, so »13. travnja 1342.« in her p. 58 n. 148 belongs to
  no. 468: the X/467 doubt above is resolved, date unchanged. She lists X/424 as an original (NAZ DON 13, DF 252 347),
  which bears on the original-or-copy question of X/424 (batch 24). X/202: »4. VIII. 1336.« against the edition's
  5 August; not changed. Her »CD X. 308« in III.2.13 is a page (p. 308 = X/235, same DL 34 010).
- **Nekić 2015 thesis, p. 62 n. 219:** »ibid., no. 156, 214« for a 1335 quarta puellaris dispute in which the king and
  queen intervened for both parties. Page 214 is X/156, but X/156 is a pledge of an estate to a wife for her dowry and
  names neither king nor queen. Not cited; the reference is doubtful.
- **Kampuš 1993:** »CD X, 243« (p. 10 n. 53) is the end of X/177 (already cited), not X/178.

## Vols VIII–X: charters that works already cited refer to (2026-12-22, `cites.py --cited`)
Every work cited for Vols VIII–X with a local PDF named by its key (94 of 247) was swept by `cites.py --volume 8 9 10 --cited`;
each reference was read in the PDF and against the charter, by eight readers (A–H below), and 790 citation rows were added (and one corrected, X/368).
Flagged from this pass: date doubts in `date_checks.csv` for VIII/023, VIII/109 (perhaps VII/28 printed again), IX/088,
IX/247, IX/248, IX/437, X/182 (IX/010 confirmed: 12 May); place of VIII/422 doubtful (Vasvár, not Pécs?); summary of IX/165
doubtful (Colossae/Rhodes, not Kalocsa). The rest below is recorded, not flagged. »My/project's conclusion« marks the readers' own judgement.
Not swept: the 153 cited works with no local PDF named by their key (list printed by the command).
**Open — to check (tick off here when done):**
- [x] Dates flagged doubtful from the literature: settled 2026-12-22 (`date_checks.csv`). Redated: VIII/109 (6 June 1291,
  = VII/28), IX/088 (14 Oct 1322, original), IX/180 (6 Feb 1325), IX/437 (1324). Kept: VIII/023, IX/247, IX/248, X/182.
- [x] VIII/422 place of issue: **Vasvár** (2026-12-22). The issuer is the chapter of St Michael »de Castro ferreo« (Pécs
  cathedral is St Peter's); the edition's »U Pečuhu« comes from its source note on the 1340 transcript. New place pl-0071.
- [x] Summaries with a doubt (2026-12-22): IX/165 corrected to »formerly archbishop of Rhodes (Colossae)« after Petrović;
  Kalocsa had its own archbishop Ladislaus in 1324 (IX/311, 428). VIII/457: the Latin (»Radine … suo nomine … pro medietate
  et pro alia medietate vice et nomine Danielis … ementi«) makes Radin the only buyer, buying half for Daniel; Novak's »Ivan
  sells half for Daniel« does not fit »ementi«. Summary kept in substance, »Radina« corrected to Radin. Doubts cleared.
- [x] X/414 (2026-12-22): linked **doubtfully** to Madžarevo (Magyarlak, Engel 2KÖ31; new place pl-0072), the project's
  conjecture: Križevci county fits the ban's itinerary (Koprivnica 21 Oct 1340, Virje 4 Feb 1341), and »Magnalak«/»Maryalak«
  would be miscopies of Magarlak. Not ruled out: Nagylak (Csanád). Open: the name Magyarlak in a 14th-century source;
  the 1344 transcript (DF 230476, Hungaricana) could show the reading. Looked at 2026-12-22: DF 230476 has two
  photographs with text (images 1 and 3, in different hands; image 3 has the years 1328 and 1353 pencilled in the margin).
  Both show the 1328 letter (»… in festo sancti Galli confessoris«) and the 1340 clause »… feria proxima post festum beati
  Martini confessoris anno domini … quadragesimo«, but in both the words before it, where the place name stands, fall on a
  crease (image 3) or the dark fold at the right edge (image 1) and cannot be read. The reading needs the parchment
  (HAZU D-V-31) or a better image.
- [ ] Transumpt dates in the inventory differ from the edition: IX/033, IX/285, X/166 (22 May / 11 July 1428), X/013,
  X/420. Needs the archive items.
- [x] Halász 2009b appendix II/III entries not yet in the existing rows of X/014, 074, 078, 115, 235, 241, 265 (reader D).
  Done 2026-12-22, read on the page images (the text layer is font garbage): the entries are now in those rows and in
  X/120, 152, 167, 219, 230, 236, 287, 351, 431, which also lacked them; IX/139 added (II.1.4, cited from Kukuljević,
  not CD; the match is the project's). Every date and place agrees with the edition. Her DL 33 582 for X/236 and 241
  (II.2.30–31) against DL 33 583 in III.2.19 and the edition is noted in both rows.
- [x] Bećir 2022 appendix 2/3 tables cite more Vol. VIII–X charters: not read (reader E). Read 2026-12-22 (PDF pp.
  316–351, printed 292–327, text layer good): 19 references to Vols VIII–X (VIII/101, 223, 380, 381; IX/147, 149, 159,
  219, 359, 396, 398, 437; X/046, 085, 215, 286, 318, 342, 364), all already with a becir2022 row. Only X/215 lacked its
  table entry, and its row wrongly said Bećir does not cite the will: corrected (p. 299, judges of November 1336, as
  in the text). X/342 and X/364 now give printed pages. The tables' other sources (MT, Notae, OIL, Lučić 1673, Statut,
  Listine) were not matched to CDC charters; »Listine I, 515« (May 1322) has no Trogir counterpart in Vol. IX.
- [ ] Nekić 2015 thesis n. 191 (»no. 210, 280 / no. 208, 344«): fits neither number nor page.
- [x] Kekez 2011 readings that differ from the project's summaries: VIII/278 (sender), VIII/342 (forgiven or granted),
  IX/288, IX/353; his »Bypouch« = Lipovac for X/312 (reader C). Read in the Latin (2026-12-22): the summaries stand
  in all four (the chapter writes VIII/278; »duximus largiendas … cumulamus« is a grant; IX/288's priest is a witness
  and the feast is 26 June; IX/353 is a one-year pledge as surety for Petar son of Henrik, now in the summary). Each
  Kekez row says so. X/312: »Bypouch« linked **doubtfully** to Lipovec near Samobor (pl-1218), as the edition's index
  and Kekez; Dickenmann 1939, 51 (stream Bipovac on the Una near Kostajnica) cited against it. The text says only
  that the ban's army stayed below the castle, which does not show who held it.
- [ ] The 547 references the sweep still lists were taken to be the readings rejected below; not compared item by item.
- [ ] Works cited for Vols VIII–X with no local PDF named by their key (153), not swept; some may be in `sources/`
  under another name (map them in `cites.py` LOCAL): acta_albaniae1 adamcek1980 andric2010 anjou17 anjou19 anjou20 anjou21 anjou22 anjou23 anjou26 anjou37 anjou43 anjou52 antolkovic2020 antonic2021 anzulovic_bibinje batelja2012 becir2021b begonja2017 begonja_nikolic2019 benyovsky2021 birin2009 blagay1897 bogovic1983 bosna2026 brdaric1993 brkanic2026 brkovic1991 brozovic1978 cepetic2015 coskovic2002 coskovic2013 csanki1894 dad2021 dazd_dominik dazd_krsevan dobronic1952 dokoza2015 drino2006 dujmovic2018 dujmovic2019 dundovic2024 engel2021 eubel1913 fabijanec1999 fabijanec2001 fabijanec2004 farlati7 fejer8_7 fermendzin1892 fraknoi1863 francic2008 gunjaca_tiniensia2 halaszmiljan2014 he_policnik heller1977 heller1978 heller1980 heller1980b hrncic1941 hunyadi2002 ivancan1904 jakovljevic2015 jakubovichpais1929 jazu_rjecnik2 jerkovic_vrucina2017 jurinic2021 karbic1991 katic2020 klaic1904 klaic1972 kosanovic2013 koszta1998 kresic2016 krmpotic2025 lexicon lucic1674 lucic1979 majnaric2005 majnaric2013 majnaric2013lap maleth2020 marasovic1985 marasovicalujevic2022 margetic1997 marijan2026 markovic_ratac mastrovic1989 matijevicsokol2014 mazuranic1908 mes3 minieri1883 nagy_ao3 nagy_ao4 nekic1997 nikolic_nasjezik34 nikolicjakus2018 novak2011 ortvay1892 ostojic1964 pajur2016 palosfalvi2014 pavicic1968 pavles2006 pavles2008 pavles2014 pavles2014b petkovic2006 petric1996 pisk2008 pisk2011 piti2000 piti2007 plese2011 popicbecir2023 por1894 puskas2023 racki1872 ravancic2004 salopekbogavcic2022 saric_susak2014 sebok2005 seletkovic2018 sidak1981 skok1926 skok1950 skok1971 skorka2013 skrinjar2015 skunca2007 soric2008 stipisic1991 stojanovic1929 strukic2025 szeberenyi2012b ternovacz2019 tkalcec2002 tkalcic1879 tkalcic1886 vegh2006 vidal_benoit12 vidas2015 vrkic2017 vrucina2023 weiss2013 wenzel1874 wertner1897 yver1903 zichy1871 zivkovic2012 zsoklt5 zsoklt7 zugaj1996

Read by me after the readers (with the leads they left): Nekić's VIII/384, 385, 389, 467 and IX/450; Vručina's VIII/409
(n. 52), X/62, 64, 65 (n. 66), IX/351 (n. 88), X/123–129 (n. 95) and X/192 (n. 134). Still open: Nekić's n. 191
(»no. 210, 280 / no. 208, 344«, fits neither number nor page), Nekić's »no. 156« (X/155 fits, a slip: not cited) and
»no. 161« of vol. 8 (IX/161 meant: not cited); Živković's »br. 330–339« is pages of X/252 (already cited). After these, the
sweep still lists 547 references: the readings rejected below.

### Reader A: Petrović 2021

- **petrovic2021, convention**: bare numbers after »CDC VIII/IX/X,« are **pages** (page ranges such as »35-7«, »552-4«, nearly always with a date that matches the charter that starts on that page). Every reference was matched by page plus date; »page N« is the charter that begins on page N, or the one ending there when the date fits only that one. No reference in the thesis used charter numbers. Printed page = PDF page − 6.
- **petrovic2021, rows outside cites.py's list**: 19 rows are for charters that cites.py did not list as candidates, because the page reading points to a neighbour of the one it offered: cdc-08-0184, 08-0270, 08-0326, 08-0472, 09-0046, 09-0315, 09-0357, 09-0358, 09-0451, and the Zadar vacancy charters of 299 n. 1470 (cdc-10-0052, 0054, 0056, 0060, 0082, 0084, 0086, 0090, 0091, 0093). n. 1470 cites bare pages »89, 92, 96, 100 … 125, 129, 131, 141, 142, 145«. Each was matched to the Zadar charter on that page, and each one's dating clause reads »vacante archiepiscopatu«. Page 96 is the end of no. 56 (starts p. 95) and page 129 the end of no. 84 (starts p. 128).
- **petrovic2021 / cdc-08-0205** (slip, not cited): 116 n. 572 has »CDC VII, 247, March 22, 1309; 289-90, August 13, 1311«. Vol. VII ends in the 1290s. These are clearly VIII 247 (no. 205, Split, 22 March 1309) and VIII 289–90 (no. 242, Gentile's letter of 13 August 1311). No row for 205. Row 08-0242 cites only 117 n. 576, where the volume is given correctly.
- **petrovic2021 / cdc-09-0232** (slip): 316 n. 1493 has »CDC IX, 287-8, April 9, 1326, In Parma«. Pages 287–8 are nos. 234–235 (Čazma 10 April and Zadar 14 April 1326), which do not fit. The date, place and content are those of no. 232 (p. 285–6). This is noted in the 232 row, which rests on its correct citations (pp. 122, 143). There is no row for 234/235.
- **petrovic2021 / cdc-10-0284** (slip): 131 n. 650 has »CDC XI, 383-6, April 15, 1337 [year should be 1338]«. This is X 383–6 (no. 284), which is already cited. No new row.
- **petrovic2021 / cdc-08-0088**: 63 n. 311 gives the date as »January 15, 105«, a misprint for 1305. The page and day match.
- **petrovic2021 / cdc-09-0221**: 49 n. 232 dates it »January 16, 1326«, and 50 n. 233 has 15 January (the edition's date). The 16 is taken as a slip.
- **petrovic2021 / cdc-09-0057**: 116 n. 574 dates it »June 19, 1322«, but the edition has 18 June 1322. Same page and content.
- **petrovic2021 / cdc-10-0039**: 132 n. 659 cites »CDC X, 73-4, February 7, 1333« for the friendship pact between Mladen III and Trogir. No. 39 (pp. 73–74) is dated 29 January 1333 at Trogir and is that pact. 7 February 1333 is the date of no. 40 (p. 75, Zadar), which is unrelated. The row is for 39, and the author's date differs from the edition's.
- **petrovic2021 / cdc-09-0315**: the edition's heading reads »1328, 20. marta«, but the project database has 1329-03-20. Petrović follows 1328 (»382-3, March 20, 1328«). Someone should check whether the project's year change is recorded and flagged (outside this task).
- **petrovic2021 / cdc-09-0165** (project data, possible error): the summary and regest say Balian was formerly archbishop »of Kalocsa«. The Latin has »olim archiepiscopo Colosensi«. Petrović (280 and n. 1338) explains that the Codex editors mistook Colossae/Rhodes for Kalocsa: Balian was archbishop of Rhodes. My own reading agrees. The project's summary_en/summary_hr ("archbishop of Kalocsa", »kaločkog nadbiskupa«) look wrong and should be flagged.
- **petrovic2021 / cdc-08-0121**: the edition heading has »23. aprila«, and Petrović uses April 23, 1307. The project's day field is 22, which may be a data error (outside this task).
- **petrovic2021 / cdc-09-0045 and 09-0046**: »CDC IX, 55-7« (29 n. 130, 124 n. 618) and »55-8« (298 n. 1463) span no. 45 (p. 55, confirmation and pallium) and no. 46 (p. 57, order to the bishops of Senj and Nin). Both rows are written. For n. 130 (election per scrutinium), only no. 45 is meant.
- **petrovic2021 / cdc-09-0358**: this is in the cited range »CDC IX, 431-5« (138 n. 689) and »429-35« (281 n. 1348) for the privileges of 21 November 1328. The author does not describe this privilege (the confessor at the hour of death), so the row says it is part of a range only. cdc-09-0354 (pp. 429–30) is covered by n. 1348's range and by 44 n. 206. It is not in 138 n. 689's range »431-5«, although the text there describes its content (appointing a canon). That is an author's range slip, and the 354 row does not claim n. 689.
- **petrovic2021 / cdc-08-0035**: 101 n. 500 has »For the period before: CDC VIII, 41-42, 1302-1303«. No. 35 (pp. 41–42, Trogir, 1302–1303) is the only charter there. Its use as evidence »for the period before« Trogir dated by the king is the author's. Its text names no ruler at the start shown.
- **petrovic2021 / cdc-08-0081**: the vicar of the Dominicans who consents is not named in the abridged Latin the project shows. The link to Alexander is Petrović's suggestion (»could have been identical«).
- **petrovic2021 / cdc-08-0392**: cited as »CDC VIII, 475, April 1318«. Page 475 lies inside no. 392 (pp. 474–486, Trogir tithe notes of 1318, copied 1341), and »Johannes Petri dyaconus« is in it. The author's »April 1318« is the date of the entry, not the charter's heading date.
- **petrovic2021 / cdc-10-0067**: Petrović identifies the privilege copied on 26 June 1333 as Honorius III's 1220 bull on Salona. The edition's text does not give the privilege's content. The identification is his.
- **petrovic2021 / cdc-10-0095, 0249, 0284, 0297, 0364, 0077, 0079, 0291**: the thesis refers to these again (pp. 129–147, 298–299), but they already have petrovic2021 rows. Nothing was added, and their `pages` were not extended.
- **petrovic2021, rejected neighbours**: all other references listed (141) are neighbours of the right charter: the charter ending on the cited page, or the bare number read as a charter number. Their date, place or content does not fit the passage. Examples: 08-0005 (sale of a boat, 6 April) beside 08-0006 (»sede vacante«, 14 April); 08-0325 (Zadar, 1 June 1315) beside 08-0324 (Trogir Franciscans, same day); 08-0263 (doge's letter) beside 08-0264 (Zadar charter dated by Alexander).

### Reader B: Stipišić & Šamšalović 1959, Stipišić 2002, Novak 1954

#### stipisic_samsalovic1959 (inventory of the Academy archive, printed pp. 298–304 = PDF pp. 13–19)
- **Convention:** every reference is »CD vol. PAGE, nr. N«. The number decides and the page is used only as a check. All signatures, dates and CD references were read on the page images (zoom 2.2). The text layer has many OCR errors: D-IH, D-1II, VIH, »ur.«, »Lll«, »4935«, »58« for 78.
- **Existing row, cdc-10-0368 (no. 467):** the scan shows »467 D-III 155 Catari 16. II. 1340. CD X 522, nr. 368.« with NO »Or. mancum«. »Or. mancum P.« belongs to the entry before it (no. 466, D-VIIa-145, a letter of King Charles dated 20. I. 133.. that does not refer to CD). The existing row's »Or. mancum (a damaged original)« should be removed. The page can be given as printed »304, no. 467«, and it is no longer an OCR reading.
- **cdc-08-0230 / 0231:** no. 294 (Pécs, 17. III. 1311) prints »CD VIII 277, nr. 231«, and no. 295 (Čazma, 19. IV. 1311) prints »278, nr. 231«. Page, date and place of no. 294 fit no. 230, so the »231« there is a slip. I cited 230 with the slip stated, because page, date and place all fit. If the rule »a wrong number is not cited« should apply even then, drop the 230 row.
- **cdc-08-0463 (not listed by cites.py):** no. 328 prints »CD VIII 566, nr. 663«. That is a slip for 463: page 566, Zagreb, 6. VII. 1320, Tr. 10. IV. 1385 all fit no. 463. I cited it on the same reasoning as 230; drop the row if the strict rule applies.
- **cdc-09-0452:** no. 401 prints »CD IX 556, nr. 452«. Page 556 holds no. 451 (Avignon, a papal letter); no. 452 (Čazma, 13 May 1331) is on p. 559. The page is a slip. I cited 452 and rejected 451.
- **cdc-10-0078 / 0058:** the text layer has »nr. 58«, but the scan reads »nr. 78«, which fits p. 119 and Zagreb, 14. IX. 1333. I cited 78 and rejected 58 (Dubrovnik, 10 May 1333).
- **Rejected page/number alternatives:** 08-0312 (Senj, p. 381), 08-0382 (»nr. 313« read as no. 382), 09-0118 and 09-0138, 10-0178 and 10-0243, 10-0320 and 10-0456. None of them fits the entry.
- **Extras not listed by cites.py:** cites.py missed these because of OCR, so their entries were not parsed. I checked all of them on the scan, and they fit date, place and archive. None has a stipisic_samsalovic1959 row yet. Rows were written for: 08-0111 (no. 278), 08-0289 (no. 299), 08-0427 (no. 323), 08-0463 (no. 328, see above), 09-0075 (no. 347), 10-0010 (no. 407) and 10-0312 (no. 461).
- **Dates where the inventory differs from the edition** (the project does not change the date; it only records the difference):
  - 08-0030: inventory 23. XII. 1302; CD and text 23 September 1302 (»mense septembri die octavo exeunte«). My conclusion: this is an inventory slip.
  - 08-0273: inventory 14. III. 1313; text »die quarto decimo intrante mense aprilis«. My conclusion: this is an inventory slip.
  - 08-0364: inventory files it under 1316, »ubi falso a. 1317«. The text has »anno incarnacionis … sexto decimo, indiccione quinta decima«, 17 January. My own reading: indiction 15 runs from September 1316 to August 1317, so the edition's 1317 is consistent with a Zadar incarnation-year style, and the inventory's correction looks wrong. This needs the `volume-dates` check.
  - 09-0180: inventory 6. II. 1325; CD 7 February. The clause is »quarta feria proxima post festum beate Agate«; this needs a calendar check.
  - 09-0209: inventory 1. VIII. 1325, »ubi falso 2. VIII.«. The DB date is already 1325-08-01 (»in octauis beati Jacobi«), so the inventory agrees with the project's correction.
  - 10-0003: inventory 10. I. 1332; text »in festo beatorum Fabiani et Sebastiani« = 20 January. My conclusion: inventory slip.
  - 10-0007: inventory 25. III. 1332; text »die XXV. februarii«. My conclusion: inventory slip.
  - 10-0064: inventory 17. VII. 1333; text »feria quinta proxima post festum beati Barnabe« = 17 June. My conclusion: inventory slip.
  - 10-0133: inventory 3. III. 1334 (after St Matthias), with an alternative of 22. IX. 1334 (after St Matthew). The edition has 22 September; the text reads »post festum beati Mathie apostoli et evangeliste«. The date is genuinely ambiguous and should be flagged for a `volume-dates` check.
  - 10-0166: inventory 18. VIII. 1335; CD 17 August (»feria quinta proxima post festum assumpcionis«).
  - 10-0186: inventory no. 433 (same signature D-III-104) dates the inserted dowry act to 13. I. 1335. The text reads »anno incarnationis … trigesimo quinto, indiccione quarta«, and the edition reads it as 1336 (Zadar incarnation style). The inventory took the year literally.
  - 10-0446: inventory 19. VII. 1341; CD 9 July (»feria secunda proxima post octauas apostolorum Petri et Pauli«). My conclusion: inventory slip.
- **Transumpt dates that differ from the edition:**
  - D-III-45, Ban Herman of Celje's transumpt (09-0033, 09-0285, 10-0166): inventory »Tr. 22. V. 1428«; CD »11. jula 1428«.
  - 10-0013: inventory Tr. 4. IX. 1375; CD 4 October 1375.
  - 10-0420: inventory Tr. 25. I. 1485; CD »potvrda bana Matije Gereba od 1. februara 1484«.
  - These would need the archive item to settle; they are not checked.
- **Places that differ from the edition:**
  - **08-0422:** inventory »(In Castro Ferreo)«, i.e. Vasvár. The text begins »Nos capitulum ecclesie sancti Mychaelis de Castro ferreo«, and the inventory's no. 468 is the Vasvár chapter's transumpt of 14. VI. 1340. The edition's heading »U Pečuhu«, the source note »prijepis kaptola pečuhskog« and the DB place pl-0017 (Pécs) look wrong. This is my conclusion, supported by the text; flag the place.
  - **09-0316:** inventory »(Chasmae)«; the act is the Zagreb chapter's at Zagreb, so the inventory looks wrong.
  - **10-0414:** the inventory has »In Maryalak«, the text »Datum in Magnalak«, and the edition's heading »U Velikoj Lokvi«. Not checked further.
- **cdc-09-0388:** the inventory's next entry, no. 390 (D-IV-39, »(Chasmae) 13. VII. 1329. Descriptio metarum possessionis Demeskfewldy in Toplicha e litteris capituli Chasmensis excerpta. Tr. 24. IX. 1347«), gives no CD reference. My own conclusion is that it is an excerpt of the same Čazma act, which concerns Demeskfeldey; the edition's source note also mentions a 1347 confirmation. It was not cited from no. 390.
- **cdc-10-0312:** the signature is printed »D-III-12«, in the sequence D-III-109, 110, 111, —, 113. It is probably D-III-112 (my conclusion). The row gives the printed form.
- **Outside Vols VIII–X, not handled:** no. 455 (D-II-79, »(Zagrabiae) 1336«) refers to CD VII 215 no. 196. I did not check it; it is out of scope.

#### stipisic2002
- **Convention:** »CD 10, dok. N, str. P«, so both number and page are given, and they agree for all three.
- **10-0289:** Stipišić gives 13.6.1338 (the edition's heading); the text reads »die duodecimo mensis iunii« (12 June), and the DB date is already 1338-06-12. This is noted in the row.
- **08-0347:** the buyer is Nikola de Piciha. Stipišić's no. 82 is a 14th-century copy of the will of »Nikola de Piciga«; he cites 347 only for the notary. My own observation: this is possibly the same man, but it is not his claim.

#### novak1954
- **Convention:** »CD vol., P, P+1« are page ranges, as in the existing novak1954 rows (CD X 466 → no. 328; 638–639 → no. 451). The charter is the one that starts on or runs across those pages and fits the passage.
- **Rejected:** 08-0153, 08-0163; 08-0258, 08-0313; 08-0449; 08-0456; 08-0459 (it ends on p. 562; 460, which starts there, fits); 09-0105, 09-0124; 10-0023, 10-0029; 10-0324, 10-0462; 10-0327, 10-0466; 10-0450. The fitting charters for notes 29–32 (10-0247, 10-0325, 10-0328, 10-0451) are already cited.
- **Note 19 (printed p. 110), »CD IX, 555, 556«:** this is for 25 February 1320, when Dragoslav, son of the late Matija Lobada, was received as a conversus by Abbot Stancije. No charter on IX 555–556 fits (09-0449, which cites.py's list offered, is the appointment of a bishop of Kotor at Avignon, so it was rejected). The act is CD VIII 555–556 = **cdc-08-0454** (25 February 1320, Hvar, Dragosije son of the late Matej Lobadis). This is the author's slip, so 08-0454 was not cited. It could be added if a slip with an unambiguous identification is acceptable.
- **cdc-09-0078 (extra):** note 25 cites »CD VIII, 549, 550 i IX, 91, 92«. The IX part was not picked up by cites.py. IX 91–92 = no. 78 (29 October 1322, the Hvar court awards to St Nicholas the land at Dolum left by Cachia, widow of Mateo Andree), and it fits. A row was written for it.
- **08-0450:** Novak is inconsistent. On p. 112 he puts Kaća's bequest in 1320 and calls her the widow of »Matija Andrijina«. On p. 125 he calls her the widow of Andrija and dates the gift 1308. The act is dated 10 February 1320 and confirms a will of 5 September 1308. Both statements are recorded in the row.
- **08-0457:** Novak says the edition's regest is wrong (the sale is to Radin alone; Ivan sells half in his own name and half for Daniel Galisić). The project's summary_en (»sells to Radina Stachielich, buying in equal halves for himself and Daniel Galisic«) should be checked against the text.

### Reader C: Kekez 2011, Kampuš 1993

#### Conventions
- **kekez2011 — convention**: always »CD V, dok. N., str. P.«, so the number is the charter number. The page was checked against the edition's printed pages for all 488 references read by cites.py. Printed page = PDF page − 12. Mismatches are listed below.
- **kampus1993 — convention**: bare numbers are pages of CD (»CD IX, 159 - 162«, »CD VIII, 504, 505« = pp. 504–505). Each reference was resolved to the charter on those pages whose content fits Kampuš's text. Printed page = PDF page. The scanner's list missed many of Kampuš's page ranges: the extra rows are marked »Not in the list« in `used_en`.

#### kekez2011: wrong numbers in the work (not cited)
- kekez2011 cdc-08-0002: the text layer of PDF p. 414 reads »CD 8, dok. 2«; the page image shows »CD 8, dok. 286., str. 345.« (n. 2056). Rejected; no. 286 is cited.
- kekez2011 cdc-08-0053/0054/0058: »CD 8. 58.« on PDF p. 426 is text-layer garbage; the image has »CD 8. dok. 193., str. 225.« (n. 2130). Rejected.
- kekez2011 cdc-08-0227: n. 2136 (p. 416) quotes Ban Stjepan V's Medvedgrad undertaking as »CD 8, dok. 227., str. 338.«. No. 227 is a Zadar pledge on p. 273, so this is a slip for no. 277 (pp. 337–338). Not cited for 227; the note is recorded in the row for 277.
- kekez2011 cdc-09-0235: »CD 9, dok. 235., str. 308.« (p. 116 n. 564) quotes Mikac's grant of Ernevec, which is no. 253 (p. 307–308). No. 235 is a Zadar vineyard sale. Slip; no row for 235. Kekez's reference to 253 is not recorded either: the rule is that slips are not cited. (kampus1993 cites 253 for the same grant.)
- kekez2011 cdc-09-0340: cited at least 9 times as »CD 9, dok. 340., str. 410.(-411.)« for Ivan I Babonić's pledge of Zrin before the Székesfehérvár chapter, 18 September 1328. That charter is no. 339 (p. 410). No. 340 is a Zadar sale of the same day (p. 411). No row for 340; the slip is recorded in the row for 339.
- kekez2011 cdc-09-0296: one hit on PDF p. 382 reads »str. 3«. This is garbled text where the note runs across lines; other occurrences have str. 358–359. No effect.

#### kekez2011: the author's date, place or reading differs from the edition (the project changes nothing)
- kekez2011 cdc-08-0023 (1302-05-30): Kekez argues that the charter, if not a forgery, cannot belong to 1302. Ban Stjepan IV is missing from the confirmation of 1 August 1299 (CD 7 no. 305) and is called late on 1 June 1301 (no. 10). This is the only document after 13 January 1295 that shows him alive (p. 79 n. 348). A dating doubt for the volume-dates stage.
- kekez2011 cdc-08-0109 (1306-06-06): Kekez holds that this is not of 1306. He identifies it with the safe-conduct of 6 June 1291 for Dujam of Krk and Radoslav Babonić, which is also printed as CD 7 no. 28 (p. 85). If he is right, it is a duplicate printed under the wrong year. Worth a check against cdc-07-0028.
- kekez2011 cdc-08-0286: dated 20 November 1313 on p. 97 (as in the edition) but 12 December 1313 on p. 402. This is inconsistent within the thesis; the edition's date stands.
- kekez2011 cdc-08-0278: Kekez makes the bishop the sender of the letter of 23 June 1313 to the Pécs chapter. In the edition it is the Zagreb chapter.
- kekez2011 cdc-08-0279: Kekez calls the bishop »Mihovil« (p. 416 n. 2138). This is a slip for Augustin.
- kekez2011 cdc-08-0342: Kekez says Frederick »forgave« Stjepan V a debt of 350 marks. The edition's summary has a grant of 350 marks added to 350 already owed. This is a difference in reading the content, not a date.
- kekez2011 cdc-08-0441 (+ 0442): n. 2141 cites both of the pope's letters of 1 October 1319 for the statement that in mid-1319 the king forbade nobles in the Zagreb diocese to take part of the tithe. Neither letter says that. The statement seems to come from N. Klaić, whom he cites in the same note. 08-0442 is in the same note but was not in the list; it is added.
- kekez2011 cdc-09-0010 (edition 12 May 1321, »tertia feria post festum apparitionis s. Michaelis«): Kekez dates it 21 May 1321, also in the caption of his facsimile (DL 66498). Needs a check of the feast reckoning and the DL original.
- kekez2011 cdc-09-0022: on p. 402 n. 2057 Kekez quotes »Datum in Ozal« for no. 22. No. 22 is dated at Zagreb (»Datum Zagrabie«); »Datum in Ozal« belongs to no. 30. The project's own conclusion: this is a slip.
- kekez2011 cdc-09-0030: Kekez gives 12 December 1321. The edition has 21 December (»in festo beati Thome apostoli«, which is 21 December). This is a slip.
- kekez2011 cdc-09-0107: Kekez dates it 24 June 1323. The edition's heading says 1322, but its text (»M°CCC°XX° tercio«) and the project's date field say 1323. Kekez agrees with the text. Only the printed heading differs.
- kekez2011 cdc-09-0183: dated 21 March 1325 on p. 114 n. 555 and 12 March 1325 on p. 115 n. 561 (the edition has 12 March). This is a slip.
- kekez2011 cdc-09-0247/0248: Kekez puts the two royal letters from Višegrad »in mid-1325« (p. 417). The edition has 15 and 25 July 1326. Only 247 was in the list; 248 is cited in the same note (»dok. 248., str. 301.-302.«) and has been added as an extra row.
- kekez2011 cdc-09-0288: Kekez dates it 26 July 1327. The edition has 26 June (»in festo beatorum Johannis et Pauli« = 26 June). He also says the priest was ordered to make good the damage, while the edition's summary says he was called as a witness to an inquiry.
- kekez2011 cdc-09-0353: Kekez reads it as Ivan I renouncing Zrin in favour of the Toth-Lovričani. The edition's summary has the king ordering the ban and others to restore Zrin's villages to the pledgees. These are different emphases; the row notes both.
- kekez2011 cdc-10-0312: the edition prints »castrum Bypouch«; Kekez takes it as Lipovac (p. 120, 389). This identification is his; the project has not checked it.

#### kampus1993: readings and doubts
- kampus1993 vol. X: all 23 candidates listed by cites.py were rejected. Each one is the »end of the previous charter« or the »number« reading of a page reference whose fitting charter is already cited from Kampuš: 34 (pp. 43–54), 37 (63), 57 (97–98), 64 (104), 65 (105), 71 (112), 153 (211), 161 (223), 177 (243), 180 and 189 (244–245, 255–256), 278 (374), 321 (456), 376 (530), 395 (562), 414 (587), 424 (599), 469 (660). Added: cdc-10-0457 (CD X 646–647, p. 6 n. 32), which was not yet cited.
- kampus1993 cdc-08-0459 (n. 10, »CD VIII, 561«): n. 10 belongs to the sentence on the pope's letter of 1 October 1319 (= CD VIII 541, no. 441), and its text says that Kažotić stayed at Avignon. On p. 561 only no. 459 fits, Augustin's grant issued at Avignon on 22 May 1320. **The project's reading.** »561« may instead be a slip for 541. Both 441 and 459 are cited; 458 (Trogir primicerius) was rejected.
- kampus1993 cdc-08-0407: Kampuš dates it 29 May 1318. The edition has 29 June (»tercio kalendas iulii«). This is the author's slip.
- kampus1993 cdc-08-0433: Kampuš names the beneficiary »Stjepan Mihajlov«. The edition has Mihael, son of Stjepan of Morović. Names inverted.
- kampus1993 cdc-08-0276 / 0342: n. 56 says that Frederick of Habsburg called Stjepan dux of Slavonia »in 1326«. The letter is of 18 February 1316 (no. 342), and Kampuš cites it there as »CD XIII, 418«, not CD VIII 418. No row for 342 from Kampuš: the reference given is not to vol. VIII.
- kampus1993 cdc-09-0036: Kampuš calls the petitioner »Ivan Ivanov, sin Jurkov«. The edition has Ivan son of Ivan son of Junk.
- kampus1993 cdc-09-0301/0302 (n. 29, »CD IX, 367, 368«): p. 367 has the end of no. 301 and the start of no. 302. Both fit Kampuš's text: the king's threat (301) and the method of collection (302). Both are cited; **the reading for 301 is the project's.**
- kampus1993 cdc-09-0291/0292 (»352 - 354«): no. 291 (p. 352, only the opening printed) and no. 292 (pp. 352–354) are both royal tithe letters of 13 July 1327. Only 292 is cited, since it covers the whole range. 291 is left out (doubtful).
- kampus1993 cdc-09-0400: Kampuš says »September 1329«; the edition has 7 November 1329. No. 401 (Székesfehérvár transcript, p. 492) was not cited because Kampuš names the Zagreb chapter.
- kampus1993 cdc-09-0382 (»CD IX, 468«, the assembly »u Krizu« 1329): no. 382 was issued at Križevci on 22 June 1329 and mentions the nobles gathered there. No. 381 (only its end on p. 468) was rejected.
- kampus1993 vol. VIII/IX: rejected as the »end of previous« or »number« readings: 08-0085, 091, 219, 239, 247, 262, 286, 291, 296, 308, 336, 350, 351, 354, 406, 424, 430, 458, 466; 09-0009, 035, 045, 062, 074, 076, 089, 130, 139, 142, 144, 157, 177, 244, 246, 252, 256, 261, 300, 320, 324, 345, 347, 350, 367, 381, 388, 395, 399, 411, 418, 419, 425, 434, 468.
- kampus1993 cdc-08-0238 (p. 16 n. 101, »CD VIII, 286«): the Krapina tithe of 1311 fits no. 238 (all on p. 286), which is cited. Kampuš says Bishop Kažotić awarded the tithe to the chapter; the edition's summary has the priest himself returning it before the chapter. No. 239 (Naples) and »no. 286« were rejected.

### Reader D: Halász 2009b, Hunyadi 2010, Koszta 2007, Szeberényi 2012, Halász 2014, Ternovácz 2017

#### halasz2009b (Halász 2009, diplomatics of the Slavonian bans' charters)
- halasz2009b, convention: in the appendix inventories (II and III) »CD IX. N« / »CD X. N« is the CHARTER NUMBER. Each entry's date and place match the charter with that number. In the body notes she writes »CD 9, dok. N, str. P«. So every Vol. IX/X candidate read as a page was rejected. All 41 Vol. X candidates are page readings of numbers whose charter already has a halasz2009b row, so no Vol. X rows were added.
- halasz2009b, cdc-09-0302 (and cdc-09-0362): inventory II.2.6 (p. 73) reads »12. X. 1327., Zagrabiae, MHLRCZ I/140.; CD IX. 362., NAZ Liber privilegiorum (C)«. The page image confirms »362«. No. 362 is a papal letter (Avignon, 12 Dec 1328), so this is the author's slip. Date, place and archive fit no. 302 (Ban Mikac's tithe ordinance, Zagreb, 12 Oct 1327). no row was written. Project's own conclusion: no. 302 is meant.
- halasz2009b, cdc-10-0235: lost-charter inventory III.2.13 (p. 89) cites »CD X. 308.« for a letter mentioned in Mikac's charter of 3 Apr 1337 (HDA NRA 1597/32, DL 34 010). That is page 308, where no. 235 starts. This is a slip in her convention; III.2.8 and III.2.16 cite the same charter correctly as »CD X. 235«. Not cited; no. 235 already has a row. (2026-12-22: now named in the no. 235 row with the slip stated, since page, archive and context all point to it.) The existing rows for 10-0235, 10-0265 (III.2.11, .12, .14, .15, .17, .18, .20), 10-0241 (III.2.19) and 10-0115 (III.2.10) do not give these appendix III entries (pp. 88–89). The rows for 10-0014, 10-0074, 10-0078, 10-0115 and others also leave out their appendix II entries. Check whether to add them.
- halasz2009b, cdc-09-0209: she dates it 1 August 1325 in inventory II.2.1 and p. 58 n. 147, and 2 August in p. 50 n. 98. The edition has 2 August. The dating clause reads »in octauis beati Jacobi apostoli«, and the octave of 25 July is 1 August. Project's own conclusion: her 1 August may be right. Check with the volume-dates skill; do not change silently.
- halasz2009b, cdc-09-0253: p. 50 n. 98 dates it »2. kolovoza 1326.«. Elsewhere (pp. 51, 57, inventory) she gives 8 September 1326, as the edition. The n. 98 date is a slip.
- halasz2009b, cdc-09-0287: inventory II.2.4 gives the place as »in Wyssegrad«. The edition's dating clause is »Datum in Alto lapide« (summary: Na Visokom Kamenu). The place differs; not changed.
- halasz2009b, cdc-09-0382: III.2.3 reads »(Mikcs banus, 22. VII. 1329.)« in the OCR text; the charter is of 22 June 1329. This was not checked on the page image, so it is an OCR reading or a slip.

#### hunyadi2010 (Hunyadi 2010, The Hospitallers in the Kingdom of Hungary)
- hunyadi2010, convention: »Smičiklas V: P-P« is always volume: pages. Each charter was chosen by content and by the matching row of Appendix A (date, archive number, issuer). Rejected because the content fits the other charter on that page or the number reading does not fit: 8-0054, 0071, 0074, 0081, 0102, 0134, 0179, 0220, 0225, 0295, 0300, 0455; 9-0007, 0082, 0155, 0206, 0241, 0254, 0283, 0294, 0309, 0312, 0315, 0324, 0342, 0377, 0395; 10-0215 (p. 285 = no. 216, already cited), 10-0241 and 10-0317 (p. 317 = no. 240, already cited), 10-0351, 10-0389 (p. 555 = no. 390, already cited).
- hunyadi2010, cdc-09-0157: not listed by cites.py, but added. Appendix A 1324.05.29.b (Filippo de Gragnana, »Smičiklas 9: 195-196, 377«) and n. 30 (»AOkl 8: 150«) fit no. 157, Philip's charter that starts on p. 196. No. 156 is the 29 May 1324 charter of the Zagreb chapter.
- hunyadi2010, Appendix A 1311.01.13.a: »Zagreb cathedral chapter, Df.230400, Df.230406 (T1346), Tkalčić Mon. civ. Zagr. 1: 450-451; Smičiklas 9, 294«. Vol. IX p. 294 holds nos. 240/241 (Naples 1326, Trogir 1326), which do not fit a 1311 charter of the Zagreb chapter. This is a slip or a reference to another volume. Not cited.
- hunyadi2010, cdc-09-0207: he dates it 8 July 1325 (Df.258479). The edition has »prije 14. jula 1325« (Datum in Wissegrad, octavo die termini prenotati). The two letters of 1 July 1325 inserted in it (Charles I; deputy count of Požega) are listed separately as »Smičiklas 9: 254«.
- hunyadi2010, cdc-09-0311: Appendix A prints »Smičiklas 9: 379-379«. The charter (15 Feb 1328, archbishop of Kalocsa) is on p. 378. This is a misprint; n. 223 cites 378–381.
- hunyadi2010, cdc-10-0352: Appendix A (p. 274, checked on the page image) gives the issuer of the 13 Nov 1339 entry (Dl.58534, Smičiklas 10: 500–502) as »Charles I, king of H«. The edition's text is the Kő chapter's report to the king. His date of 13 Nov agrees with the project's date, though the edition's heading has 6 Nov. The issuer differs.
- hunyadi2010, cdc-08-0226: the n. 322 reference cites Tkalčić's edition (Mon. civ. Zagr. 1: 82–83), not Smičiklas. The link to no. 226 rests on Appendix A, which matches Tkalčić 1: 82–83 to the 13 Jan 1311 charter of Ban Stephen. The charter does contain »Cruciferorum de sancto Martino«.
- hunyadi2010, cdc-09-0343: listed in his Appendix A with no comment in the text that was looked at. It is recorded only as an appendix listing.

#### koszta2007 (Koszta 2007, members of the Požega chapter)
- koszta2007, convention: »Sm. V: P« means pages. Each charter was chosen by the person Koszta cites it for (Theophilus, Demetrius, Peter, John), checked in the charter text.
- koszta2007, cdc-08-0100: not listed by cites.py, but added. In n. 91, »Sm. VIII: 107., 112.« refers to p. 112, the end of no. 100 (Požega chapter, 23 Nov 1305, »per manus magistri lectoris Demetrii«). No. 101 (Trogir), which starts on that page, does not fit.
- koszta2007, cdc-10-0198: n. 113 cites Sm. X: 267–271 for Peter, cantor of Požega, as witness. The charter mentions only an unnamed man of the Požega chapter at the Čazma inquiry. Calling him Peter is Koszta's reading, perhaps taken from no. 190.
- koszta2007, rejected: 8-0008, 0009, 0030, 0033 (a Požega charter without Theophilus; n. 83 »39-41« fits no. 34), 0096, 0107; 9-0385, 0439, 0474; 10-0189, 0197, 0307, 0358, 0431 (p. 612 = no. 432, already cited), 0447.

#### szeberenyi2012 (Szeberényi 2012, the predialists of Rojc)
- szeberenyi2012, convention: he gives both page and number (»CD IX. 567. (458. sz.)«), so the number decides. »CD IX. 462. sz.« (p. 301 n. 69) is a charter number, so the reading of cdc-09-0377 as page 462 was rejected.
- szeberenyi2012, cdc-09-0088: dated 14 October 1322 (DL 49 620) in his appendix; the edition gives only »1322«.
- szeberenyi2012, cdc-09-0458: he names the deputy judge »Lóránd comes«; the project's summary has Leonard. The Latin form was not checked.
- szeberenyi2012, rejected (page readings): 9-0087, 0359, 0376, 0377, 0457, 0460; 10-0446, 0471.

#### halasz2014, ternovacz2017
- halasz2014: »CD N, dok. N, str. P«; all three candidates (9-0054, 10-0102, 10-0348) fit.
- ternovacz2017, convention: »CD 8, str. 363« and »CD 10, str. 588-589« are pages; the archive numbers and contents fit no. 303 and no. 415. Rejected: 8-0302, 10-0414.

### Reader E: Bećir 2021, 2022, Jakšić 1991, 2000, Ivšić 2014, Vručina 2022, Popić & Bećir 2022, Nikolić Jakus 2026, Giamboni 2025

#### Conventions decided
- becir2022, becir2021, vrucina2022, popicbecir2022, giamboni2025, nikolicjakus2026: »dok./doc. N, str./pp. M«, so N is the charter number; every reference checked against the page given. Printed pages: becir2022 = PDF − 24 (Appendix 2 = Kurija/judges table, printed 294 ff.; Appendix 3 = consuls, 324 ff.); becir2021 = PDF + 20; vrucina2022 = PDF + 237; popicbecir2022 = PDF − 9 in the Acta file (introduction and edition); giamboni2025 = PDF − 16.
- jaksic1991, jaksic2000: bare »CD, VIII, 254« is a **page** (unambiguous: CD VIII 332 = the Matafar sale at Rača on p. 332, no. 273; CD X 625 = Pelegrina's dowry, no. 442, as already recorded). Printed pages: jaksic1991 = PDF + 92; jaksic2000 = PDF + 16. All number readings (»no. N«) rejected.
- ivsic2014: explicit »Cod. dipl. VIII, str. N« = page; printed page = PDF + 94. When a page holds the end of one charter and the start of another, the one containing the quoted words was taken.

#### Slips and references that fit no charter (not cited)
- becir2022, cdc-08-0352: »CD, VIII, dok. 352, str. 304« (p. 92 n. 235, for 6 February 1312 when only the three consuls, no podestà, are named) – no. 352 is June 1316 (p. 429). Page 304 is cdc-08-0252 (6 February 1312, Trogir), which fits; a slip for dok. 252 (my conclusion). cdc-08-0252 has no becir2022 row: a lead to check.
- becir2021, cdc-08-0380: cited »dok. 380, str. 362«; the number and context fit, the page should be 462. Row written, slip stated in the row.
- jaksic1991 n. 45 »CD, VII, 99« for Miha's 1302 purchase on Pašman below Kruna: fits cdc-08-0030 (CD VIII p. 32, 1302, sale on Pašman to Mika de Martinusio, text mentions Krun-); probably a slip for VIII, 32 (my conclusion). Not cited; cdc-08-0030 has no jaksic1991 row.
- jaksic1991 n. 74 »CD, IX, 445« (1329, Vučina gives land at Rača, »Firini lassi«, to be planted): p. 445 lies inside cdc-09-0362 (papal letter, Kotor); no. 445 is a house sale. Fits cdc-09-0371 / cdc-09-0372 (4 March 1329, planting contracts on Vučina's land at Rača, CD IX p. 455): probably a slip for 455 (my conclusion). Not cited.
- jaksic1991 n. 82 »CD, X, 237« (1335, Nikola son of the late Vučina Pećar as witness): p. 237 holds cdc-10-0170/0171 (royal acts, Višegrad), no. 237 is a Krk act; none names him. Unresolved; nothing cited.
- jaksic1991: CD VIII 321 (n. 54), 356 (n. 56), 386 (n. 57), X 141 (n. 80), X 159, X 165 (n. 81), X 625, X 642 were not listed (already cited or not found); not looked at.
- jaksic2000 p. 22 n. 19: »CD, IX, 528« for Lompre de Ciualelli's widow Stana holding six shares at Tršci in 1330 – cdc-09-0429 (p. 528) does not mention Stana or the Ciualelli. The existing row cdc-10-0054/jaksic2000 already repeats this »1330 (CD IX, 528)«; probably Jakšić meant Stana's will of 1333 (CD X 92) (my conclusion). Only n. 14 cited for 09-0429.
- jaksic2000: the other vol. X candidates (10-0053, 0092, 0226, 0298, 0312, 0376, 0412, 0438) are page readings whose charter is already cited from this work (10-0054, 10-0227, 10-0313, 10-0377, 10-0299); rejected. Stana's will is also cited at p. 24 n. 29 (CD X, 92), which the existing cdc-10-0054 row (»22 and n. 19«) does not list.
- ivsic2014: »(1330., Cod. dipl. VIII, str. 511)« for »in Bibano tres partes gognay vnius vinee mee… super terram dicti monasterii« – vol. VIII has no 1330 charter; the words are in cdc-09-0418 (CD IX p. 511, 15 April 1330, Zadar). A volume slip (my conclusion); 08-0413/0414 rejected, 09-0418 not cited – a lead.
- ivsic2014: »Cod. dipl. X, str. 88« (Pašman) is cdc-10-0051, already cited; existing row gives page 119, but the quote is on PDF p. 24 = printed 118.
- vrucina2022, cdc-10-0389: »CD 10, dok. 389, str. 570–571« (p. 269 n. 131) quotes »Petrus filius Dryse, Borg filius Iwan… prediales ecclesie Zagrabiensis« – no. 389 is a Trogir council act (p. 554); the words are in cdc-10-0398 (16 August 1340, Višegrad, p. 570). Slip for dok. 398 (my conclusion); 10-0398 has no vrucina2022 row – a lead.
- vrucina2022, cdc-09-0310 n. 107: the same »CD 9, dok. 310, str. 377« is given for a renewal of the Hospitaller agreement in 1340 by Fulco Rocafolli; no. 310 is the 1328 transcript. Only n. 106 cited.
- nikolicjakus2026, cdc-08-0442: »CD 8, doc. 442, p. 625« is a slip for CD X no. 442 (Pelegrina's dowry 1341), already recorded under cdc-10-0442; rejected.
- giamboni2025, cdc-10-0005: »CD, vol. 10, doc. 5« for an unnamed daughter of Cosa de Saladino married to Madio de Varicassi (p. 142 n. 360) – no. 5 is a sale on Lastovo with neither name. cdc-10-0004 (6 February 1332, Zadar) names Madius de Varicassis and the Saladini; perhaps a slip for doc. 4 (my conclusion, not checked further). Not cited.

#### Dates, places and readings that differ from the edition (recorded in the rows, nothing changed)
- becir2022, cdc-09-0437: edition »(1330.)«; Bećir dates the lease to May 1324 (judges Dessa and Frederik in office March–April 1324). For volume-dates review.
- becir2022, cdc-08-0326: Bećir holds that Matej Zorijev was re-elected for ten years, not five (CD and Popić & Bećir's text, after Lučić's Memorie); Lučić's Notae and manuscript have X.
- becir2022, cdc-08-0346: Bećir dates the Šibenik envoy's appearance 24 March 1316 (Notae); Lučić's copy and the edition have 23 March 1316.
- jaksic1991, cdc-08-0273: price 50 pounds in Jakšić, 500 (»librarum quingentarum«) in the edition.
- jaksic2000, cdc-09-0429: Jakšić says »26 pounds a year«; the text gives 26 small pounds as the price of the cession. Tregci/Terçici in Luka = Tršci is his identification.
- vrucina2022, cdc-09-0302: dated November 1327 by Vručina; edition 12 October 1327.
- vrucina2022, cdc-09-0456: »Karlov mandat iz 1329.«; edition 14 June 1331.
- vrucina2022, cdc-09-0387: John of Gorica as bishop's secretary »in June 1329«; the charter is dated 11 July 1329.
- vrucina2022, cdc-09-0310: she calls the transcribing abbot Engelhard »of Topusko«; edition: Cistercian convent of St Mary, place »(Kraj Zagreba)«.
- vrucina2022, cdc-09-0167: she says Gradec got the right to judge people caught on chapter lands; the printed text has Gradec promise not to seize anyone on the chapter's lands nor hold its subjects without the chapter's court (my reading).

#### Possibly missed by cites.py (not listed by cites.py, not examined)
- vrucina2022 cites ranges and later items in the same note that cites.py's list does not list and that have no vrucina2022 row: CD 8 dok. 34, 94, 204, 231, 289, 314 (n. 138), 408–409 (n. 52); CD 9 dok. 351 (n. 88); CD 10 dok. 62, 64–65 (n. 66), 123–129 (n. 95), 192 (n. 134). Only cdc-10-0089 and 10-0120 have rows. Worth a second pass.
- becir2022 Appendix 2/3 tables and notes cite many more vol. VIII–X charters; only cites.py's list's candidates were checked. (2026-12-22: the tables read in full; see the checklist.)

### Reader F: 22 smaller works

#### The key nekic2015 (important)
- (Resolved: `cites.py` now maps nekic2015 to `nekic2015_thesis/`, and the thesis was read by readers G and H.) - **nekic2015**: `literature.csv` describes nekic2015 as the **CEU MA thesis** (»Oligarchs, King and Local Society: Medieval Slavonia 1301–1343«, 2015), and its existing rows (e.g. »62 and n. 218«) are thesis pages. The sweep had read `secondary/nekic2015/nekic2015.pdf`, which is the **article** »The Oligarchs and the King in Medieval Slavonia, 1301–1342« (`review.md` already says this, and that the article was not cited because its journal was not verified). That does not match the data, so the rows I wrote use key nekic2015 with **the thesis's printed pages** (`secondary/nekic2015_thesis/`, printed page = PDF page − 9). All 15 charters listed are cited in the thesis in the same words. If the article should get a key of its own, its journal is now known: Nekić 2021 (nekic2021) n. 26 cites it as »Südost-Forschungen 74/1 (2015): 9-11«. The article prints no page numbers in the OCR text, but Nekić 2021's references (pp. 9-11, 15-16) suggest that article page = PDF page. That is my inference and is not checked against the printed journal.
- **nekic2015**: the thesis has many more CD VIII–X references than the article (e.g. VIII 106, 139, 161, 208, 243, 276, 301, 377, 383–385, 389, 423, 456, 463; IX 10, 81, 84, 102, 104, 116, 150, 194, 200, 413, 450, 463). cites.py was not run on `nekic2015_thesis` (it scanned the article). It should be: `python -I pipeline/cites.py --volume 8 9 10 --in nekic2015_thesis --key nekic2015`. Not done here.
- **nekic2015 / 08-0361**: Nekić says the charter is wrongly dated in the edition and follows Engel. The project's date is already 1317-12-20 (the edition prints 1316). This agrees with the project's date. No change is needed.

#### Wrong numbers, pages read as numbers, other volumes
- **bartulovic2022 / CD X, str. 617-618** (n. 72): no Krk donation of 1350 is on CD X 617 (10-0435 is Topusko 1341). In n. 45 the same work cites »XI, ... str. 617-618 Krk, 1350«, so »CD X« in n. 72 is an **author's slip for CD XI**. 10-0435 was rejected.
- **bartulovic2022**: »CD X, str. 312-313« is 10-0237 (Krk 1337, already cited). »CD X, str. 474-476« is 10-0334 and »483-484« is 10-0339 (both already cited). 10-0236, 10-0333 and 10-0338 were rejected (only the page boundary pointed to them). »CD VIII, str. 446-447« is 08-0366, not 08-0365 (Trogir).
- **bogovic1988 / bogovic2015 / bolonic1973**: »CD X, 363-371« (and Bogović 2015's »363-367«) are the papal letters of 7 January 1338, 10-0272–0274, already cited. 10-0271 was rejected. Bogović 2015 attaches n. 27 (»CD X, 363-367«) to Ivan's promotion to Split in 1348. The citation does not fit that sentence and probably belongs to the 1338 letters on the previous page (my reading).
- **bogovic1988 / CD X, 365** (p. 26 n. 51): this is a page in the 1338 papal letters, which name archdeacon Jakov, archpresbyter Juraj and primicerius Ivan. It is not no. 365 (a Zadar release of 1340). 10-0365 was rejected.
- **bogovic1988 / CD VIII, 173, 180** (p. 16 n. 3): these are pages. 173 is the end of 08-0160 and 180 is inside 08-0161, and both name Bishop Nikola of Senj. I added 08-0161, which cites.py had not listed. 08-0173 was rejected.
- **bogovic1988 / CD IX, 57** and **bogovic2015 / CD IX, 57-58**: pages of 09-0046. 09-0045 and 09-0057 were rejected. **Date**: Bogović 1988 writes »17. II. 1322«, but the edition and the project have 17 March 1322. Bogović 2015 gives no day.
- **boric2020**: Borić gives the document number explicitly. 09-0311 was cited, and 09-0310 and 09-0378 were rejected. 10-0389 (from the table, p. 15) was rejected because the text says »dokument 390«, and 10-0390 is already cited.
- **brgles2011**: the convention is pages with dates. »CD X, 378« (Barchagnum Pagi, 8. IV. 1338) is still 10-0281 (pp. 376–381), so 10-0378 was rejected. »CD X, 96« (19. IV. 1333) is 10-0056, already cited, so 10-0096 was rejected.
- **gulin1998**: the convention is pages (»str.«). »CD X, str. 446-447« is 10-0316 and »425-432« is 10-0309; both are already cited. »588-589« is 10-0415, also already cited. 10-0315, 10-0308 and 10-0414 were rejected.
- **gulin1998 / 10-0352**: Gulin and the edition's printed heading give 6 November 1339. The project's date field has 1339-11-13. Gulin also says »only twelve days later« than 26 October, which would be 7 November. I did not judge this under `volume-dates`.
- **gulin1998 / 09-0331**: Gulin says the charter »uređuje posjed Bazakuz«, but the project's summary names Kamar and Naradteleky. I did not check whether »Bazakuz« is in the text.
- **gulin1998 / 08-0358**: Gulin calls the estate »Novoselo«, and the edition has Wyfolu (Hung. Újfalu, »new village«). The identification is Gulin's.
- **hrg1977** (OCR pages): the convention is pages. IX 30 is 09-0022 (St George at Žumberak, 1321). IX 343 is inside 09-0285 (Moravče, 1327, which names the church of St John the Baptist). IX 384 is inside 09-0316 (Čičan bounds, 1328). 09-0021, 09-0030, 09-0343 and 09-0384 were rejected. 10-0413 was rejected because X 587 is 10-0414, already cited. I did not check the numbers against the page image: each fits its date and content in the OCR text.
- **janekovic2019**: pp. 77-81 is 10-0043, and 10-0042 was rejected.
- **karbic2008**: explicit »dok.« numbers. I also added 08-0365 (n. 2, »dok. 365, str. 446«) and 09-0239 (n. 19, »dok. 238-239«), which cites.py had not listed. **10-0182**: Karbić places the Zadar-mediated settlement in October 1333, and the edition dates the note 1335 (»U Ninu?«). The project does not change it. **09-0238/0239** are of May 1326, but Karbić cites them in a paragraph about 1328 (the Split arbitration), »Za Trogir«. They concern Juraj's border quarrel with Trogir.
- **kekez2008 / 09-0253**: Kekez cites it for Mikac taking the Drava towns, Koprivnica among them. The charter itself only places Erneuch between Koprivnica and Ryucha and rewards Matej. The link to Koprivnica's capture is Kekez's.
- **klaric1935 / CD IX 175**: Klarić's convention is not certain from this page (»CD XIII 304« is also bare). The content (Grubiša and Radoslav's pledge in Luka, 1324) fits **no. 175**, and 09-0141 (King Charles, 1324) does not fit. I read it as a number; that is my reading.
- **matijevic2008 / CD X, str. 63** (n. 30): this is 10-0037, already cited, and 10-0036 was rejected. **n. 37** lists pages 26, 38, 39, 169, 212, 224, 362, 459 and 558 as documents that name voivode Thomas of Transylvania. I checked each one in the text. 26 → 10-0022, 38/39 → 10-0030, 169 → 10-0111, 212 → 10-0153, 224 → 10-0161 and 558 → 10-0391 all name »Thoma woywoda Transiluano«, and I wrote rows for them (the last five were not in the cites.py list). **Page 362** (10-0270/0271) and **page 459** (10-0322/0323) do not name the voivode in the project text: they are unresolved. These may be an author's slip or a text the project lacks. No rows were written for them.
- **pavles2024**: »CD, sv. X. 9. II. 1335., str. 199« is page 199, which is 10-0143 (Čazma, 9 February 1335) and already cited. cites.py misread »X. 9.« as page 9. 10-0006, 10-0007 and 10-0009 were rejected.
- **petric2010**: the convention is pages. VIII 459 is 08-0377 (not 0376), VIII 557/558 is 08-0456, and X 286 is 10-0216 (»U gradu Beli«, not 10-0217). 08-0376 and 10-0217 were rejected.
- **pisk2011b**: CD 9, 464 is 09-0378 and CD 9, 485 is 09-0394. 09-0377, 09-0464 and 09-0395 were rejected. CD 10, 117 is 10-0076, already cited, so 10-0075 and 10-0117 were rejected. CD 10, 592 is 10-0418 (the road from the Gračenica market); 10-0419 is already cited.
- **rilovic2026**: the table (pp. 81–82) and the notes use **document numbers** (»CD X, 82« = dok. 82, and so on). All the page-based vol. X candidates (0045, 0046, 0087, 0095, 0129, 0130, 0162, 0216, 0217, 0314) are already-cited numbers and were rejected. The »ibid« candidates (10-0027, 0031, 0060, 0108, 0132, 0423) are numbers in Birin or Spl. spom., not in the CD, and were rejected. 08-0113 was rejected because »CD VIII, 127« is no. 127.
- **zivkovic2011 / »Codex diplomaticus vol. X, br. 330-339«** (OCR, p. 129 n.): the reference is to the 1337 Dubrovnik judgement on the Kotor statute and the bishopric. That is 10-0252, printed from p. 330 (no. 253 starts on p. 339), and it is already cited. »br.« here means pages, not numbers (an author's or printer's slip). 10-0330 was rejected.
- **begovic2023**: »CD, 10, str. 173-176« under 28 June 1334 (Garić) is 10-0115, and 10-0114 was rejected.
- **bracanovic2019**: pages. VIII 562 is 08-0460 and IX 309 is 09-0254. 08-0459 and 09-0309 were rejected.
- **bartulovic2022 / 09-0133**: the authors date the Krk act 1323. The edition prints 1323, and the project's date is 1322-12-30. This is noted, not changed.

#### Not looked at
- I read only the pages listed by cites.py, and the thesis pages for nekic2015. I did not scan any of the works for references that cites.py missed, apart from those noticed on the pages read (08-0161, 08-0365, 09-0239, 08-0130, 09-0019, and the Matijević n. 37 list).

### Reader G: Nekić 2015 thesis
- nekic2015 (convention): references are »CD vol. N, no. X, P« (charter number, then printed page). The page was checked against the edition for every row (vol. 8: printed = PDF − 10; vol. 9: printed = PDF − 11) and matched in all accepted cases. The thesis is a born-digital PDF; no OCR readings were involved. Thesis pages are given as printed (PDF − 9).
- nekic2015 cdc-08-0002, cdc-08-0192: rejected. PDF pp. 83–84 nn. 247–248 cite »Fejér, Codex Diplomaticus, vol. 8, 1, no. 192, 408-9« (the Treaty of Kassa, 1311), not CDC. Neither CDC VIII no. 2 (Charles II's wheat for Ban Pavao, 1301) nor no. 192 (legate Gentile, 1308) fits.
- nekic2015 cdc-08-0139: rejected (author's slip). n. 173 (thesis p. 49) »CD vol. 8, no. 139, 171-2« is cited for Ban Nicholas in Križevci on 17 January 1324. CDC VIII 139 is a Bač chapter sale of 1308 on edition p. 151. The reference meant is CD IX no. 139, 171-2 (= n. 175), so n. 173 was added to the row for cdc-09-0139.
- nekic2015 cdc-08-0161: rejected (author's slip; IX/161 meant, not cited). n. 176 (thesis p. 50) »CD vol. 8, no. 161, 200« is cited for the royal confirmation of 19 July 1324 to a group of nobles from Križevci county. CDC VIII 161 is Cardinal Gentile's 1308 Hvar case. The reference meant is CD IX no. 161 (19 July 1324, King Charles confirms Béla's privilege for Juraj son of Juraj and Elias son of Grgur of Sebnuche; edition p. 200). cdc-09-0161 has no nekic2015 row. It is a lead, not written: thesis p. 50 n. 176.
- nekic2015 cdc-08-0463: the thesis (p. 43 n. 152) says Paul promised Dimičkovina to Peter called Castellan »in 1322«. The edition dates the charter 6 July 1320, and the main text says »as late as 1320«. I take 1322 to be a slip (my conclusion). The row states the difference.
- nekic2015 cdc-09-0259: Nekić cites it as the king's 1326 grant to Nicholas of Ludbreg. The CDC document is Count Benedict of Moravče's record of 18 December 1326 reciting that grant, not the royal charter itself. The row says so.
- nekic2015 cdc-08-0276 / cdc-08-0301: Nekić's n. 104 says that Nicholas and Aga of the Ača kindred served the Babonići in the 1310s. In 08-276 I find »Agk« (named by Count John) and »Nicolaus filius Arlandi« (named by Count Radoslav). Linking them to the Ača kindred is Nekić's claim (after Klaić, Zagreb), which I did not verify. 08-301 was cited twice (p. 32 n. 104 and p. 41 n. 142), but cites.py's list listed only PDF p. 41.
- nekic2015 cdc-08-0383: also cited on thesis p. 47 n. 163 (»CD vol. 8, no, 383, 465«, with a comma). cites.py listed only PDF p. 62; both pages are in the row. Nekić's identification of »Wyuar« with Novigrad (Újudvar) is not tested here. The gazetteer has Wyuar as doubtful.
- nekic2015 leads not listed by cites.py (page numbers match the edition). Read afterwards and cited: VIII/384, 385, 389, 467 and IX/450 (`cites.py` now reads »vol,«, »no,«, »ibid. vol. 8, no.« and »no. 384, 466; no. 385«):
  - cdc-08-0467, thesis p. 29 n. 92: »ibid. vol. 8, no. 467, 572-3«, a Babonić land donation of 26 Sept. 1320 (edition p. 572).
  - cdc-08-0384, cdc-08-0385, cdc-08-0389, thesis p. 47 n. 163: »no. 384, 466; no. 385, 467; no. 389, 470-1«, the late-1317 royal charters for Zagreb town and Bishop Augustin.
  - cdc-09-0450, thesis p. 52 n. 188: »CD vol, 9, no. 450, 556«, the Rakovec nobles' estate Chehy, »racione mortis Abre«, seal lost in Wallachia.
  - cdc-09-0161: see the cdc-08-0161 entry above.
  The scan probably missed these because of »ibid. vol.«, »no,« and »vol,«.
- nekic2015 (not checked): thesis p. 53 n. 191 cites »CD vol, 9, no. 210, 280« and »ibid., no. 208, 344« for Martin as homo regius / homo bani. These page numbers do not fit vol. IX nos. 208/210 (edition pp. ~255–260), so they may refer to other numbers or another volume. I did not check them.

### Reader H: references found by following lists
- nekic2015 (convention): Nekić cites »CD vol. N, no. M, P« / »CD VIII, doc. M, P« — M is the charter number, P the printed page (checked against existing rows and edition pages, vol. 8 offset 10, vol. 10 offset 11). 36 of the 37 references listed are only the page part of a reference to another charter (e.g. »no. 23, 26«, »no. 361, 439-442«, »no. 31, 39-40«); all rejected. The charters actually meant (08-0106, 0161, 0211, 0243, 0276, 0301, 0377, 0383, 0456, 0463; 09-0038, 0102, 0104, 0150, 0194, 0384, 0413; 10-0014, 0169, 0210, 0213, 0220, 0235 …) are already cited or in another reader's set. 08-0409 candidate (PDF p. 84) is Fejér, CD 8/1, no. 192, p. 409 — not this edition; rejected. Not checked here: whether 08-0161 (»no. 161, 200; DF 209121«, PDF p. 59, n. 176) is cited by the other reader — it is not in charter_literature.csv yet.
- nekic2015, cdc-10-0156 / cdc-10-0155: p. 62 n. 219 (PDF p. 71) cites »ibid. [CD vol. 10], no. 156, 214« for the 1335 case where king and queen intervened for both parties over a quarta puellaris. No. 156 (Srijem chapter, Martin son of Ban Andrija pledges Tovarnik to his wife Clara) does not fit; no. 155 (Ban Mikac to King Charles, 29 May 1335, on the queen's and king's letters about Clara's quarta puellaris in Zombothel) does, and it ends on printed p. 213/214. My conclusion: Nekić's number is a slip for 155. Not cited (10-0155 not in cites.py's list); the coordinator may want a nekic2015 row for cdc-10-0155 at »62 n. 219«.
- becir2022 (convention): »CD, X, dok. N, str. P« / »dok. N, P–Q« — N is the charter. 10-0516 and 10-0517 are the pages of dok. 364 (already cited); rejected.
- becir2022, cdc-08-0448: Bečir (89 n. 320) groups it with documents »between 1317 and 1320« (edition: 1319?). The project dates it 1 June 1315 (date_check, after Lučić's notarial copy, Popić–Bećir 2023), and the deed is given to Matheus Sori as podestà, i.e. under Matej Zorijev — so, on the project's date, it does not show these nobles in town after Matej's fall. My observation; the row says plainly that Bečir follows the edition's date.
- dundovic2025, cdc-10-0129: »CD10, dok. 84, 129« = page 129 of no. 84 (already cited); rejected.
- giamboni2025 (convention): »CD, vol. N, doc. M, pp. P«. 10-0092/0093/0094 are the pages of doc. 54 (already cited); rejected. 10-0313 cited: Giamboni calls Priba's husband Giovanni; the charter has »Cuue de Ceuallellis« (Čuva) — taken as the same man by Giamboni, not checked further.
- rilovic2026 (convention): »CD X, dok. N, P–Q«, N the charter number, confirmed on every page listed (PDF pp. 16, 17, 21, 26, 34, 35, 37, 41, 49, 51, 56, 60, 62, 66). All 19 candidates are page parts of references to dok. 82, 127, 137, 148, 224, 225, 264, 271, 286, 442 (all already cited); none came from an »Isto« reference. All rejected.
- vrucina2022 (convention): »CD 8, dok. N, str. P (year)«. In n. 138 (p. 270) the doc numbers 34, 94, 204, 231, 289, 314, 339 all fit (years and pages match the edition); cited. 08-0530/0531 (»dok. 431, 530–531«) and 10-0564 (»dok. 395, 564«) are pages; rejected.
- vrucina2022, cdc-08-0409: n. 52 (p. 257) cites »dok. 408–409, str. 505–507«; only 08-0408 was in cites.py's list. 08-0409 (Charles confirms Béla II's and Emeric's privileges, same day) fits the passage equally and has no vrucina2022 row — the coordinator may add one at »257 n. 52«.

## Vol. XI literature search, batch 1 (2026-12-23, 20 charters, 15 sites)
Batch: 11-0201–0203, 0134, 0253 (with 0205), 0452, 0034, 0192, 0089, 0174, 0366, 0040, 0157–0158, 0343, 0380, 0447–0448, 0095, 0138.
- cdc-11-0205 / cdc-11-0253: one document printed twice. 253 is the original (DL 33741, »post festum beati Martini«); 205 is Kukuljević's copy, which reads »Mauri«. Halász 2014 and Anjou XXX no. 809 both treat them as one. Both are now dated 17 Nov 1346; linked `same`. The archive's 1356 for DL 33741 is judged a catalogue error (the project's conclusion).
- cdc-11-0034: still doubtful. The text has »MCCCL tercio«. Halász's lists of officials favour 1343, and Anjou XXVII no. 100 takes 1343 from the CDC (the date is hidden under the seals and plica), so it is not a second witness. To be read under the plica on AHAZU D-IV-11.
- cdc-11-0138: corrected to 19 Jan 1345 (»duodecimo die octavarum diei strennarum«; Anjou XXIX no. 52; transcript DL 41058).
- cdc-11-0200: dated 12 Oct 1345 after Anjou XXIX nos. 700–704.
- cdc-11-0452: the 15 April 1350 is not in the text. Acta Albaniae I no. 70 dates the despot's letter »1350, mense martii«, and it was registered in Dubrovnik on 27 April. Porčić gives »before 27 April«. Jireček's »ante 15 aprilis« (Spomenik XI 29) is probably where the CDC's day comes from. The stored date (15 April) is still to be settled; the date check note says so.
- cdc-11-0174: the archive (DL 33594) dates it 1 Sep 1345; the dating clause gives 23 Aug. Not changed.
- cdc-11-0095: Strukić (2025, p. 67 n. 261) names the reeve »Gergen villicus de foro Zelina in Moroucha«. The CDC prints »Sergen villicus de Zelna in Moroucha« (scan checked: Sergen). He may have read the 1408 transcript (DF 230476, Hungaricana record 34187). Not changed.
- cdc-11-0203: Anjou XXX no. 19 is a parallel papal letter to the ban of Mačva (Reg. Vat. 168, fol. 213, no. 256) that the CDC does not print. Acta Clementis VI (Tăutu 1960), pp. 108–109, is a newer edition of the papal letters (not local).
- cdc-11-0158 (and 157, 192): Isailović 2019, »Povelja bana Stjepana II Kotromanića knezu Ivanu Nelipčiću« (Istorijski institut Beograd), is probably a newer edition of 158. Not downloaded (needs approval); see `searches.py todo`.
- Brechow / Breç (157, 158, 192): Isailović and Jakovljević 2012 locate Brečevo in the field of Kanjane (Petrovo polje), with Kamičac in Promina. The place rows stay doubtful until the gazetteer step weighs it.
- cdc-11-0174, Bokoucha: Pálosfalvi (2014, 15, 56–57) identifies Bakolca with (Donja) Bukovica in Körös county and cites CD XI 225–226 for Egidius. That the CDC's Bokoucha is Bakolca is the project's reading (Anjou XVIII no. 543 also has »Bakolcha-i Egyed«). Gazetteer step.
- mirnik2020: his catalogue no. 94 (the 1344 mint lease) gives the CDC reference »11/1913: 124, No. 91«, which is his no. 93. The quoted text is XI/125, and XI/125 is cited (the project's identification).
- strukic2025: »Smičiklas 1913, 84, br. 74« (1209, King Andrew) is CDC III no. 74, and »1913, 119–120, br. 78« is CDC X no. 78 (cited elsewhere as 1912). Both slips are rejected for Vol. XI. »1913, 546, br. 415« is given in n. 137 for Topusko in 1326 and does not fit XI/415; not cited.
- brkanic2026: in n. 480 »CD XI, str. 508–570« is a misprint for 568–570 (XI/432, DL 4108).
- `cites.py` did not read »Codex diplomaticus, 11/1913: 46, No. 34« (Mirnik) or the author-date form »Smičiklas 1913, 129, br. 95« (Strukić). It reads both now. Strukić's and Mirnik's Vols. VIII–X references in these forms are still to be read: the `--cited` run at the end of a volume will list them.
- palosfalvi2014 cites Vol. XI by page only (»vol. XI, 225–26«). 26 further page references are listed by `cites.py --in THE_NOBLE_ELITE_IN_THE_COUNTY_OF_KOROS_K.pdf` and are not yet read (only 174 done). The file is not named by its key, so `--cited` does not find it.
- Academia.edu downloads (2026-12-23, user's yes): ternovacz2025 cites »CDCr XI, 266–267« for Louis's letter (XI/203); `cites.py`'s
  alternative reading XI/202 (»the end of no. 202«) is rejected. He gives Acta Clementis VI 110–111 for the parallel letter to the ban of
  Mačva (= Anjou XXX no. 19). vojvodic2023 cites the 1346 letters through Theiner; its numbers agree with the CDC's source notes (201 =
  Mon. Hung. I no. 1061, 202 = Mon. Slav. no. 282, 203 = no. 281). XI/201 alone comes from the register of year III, the others from year IV:
  not checked. lala2008 (CEU thesis) has no Vol. XI reference. Ternovácz 2025: the volume's editors and place are still to be filled in literature.csv.

## Vol. XI literature search, batch 2 (2026-12-23, 20 charters, 15 sites)
Batch: 11-0193, 0216, 0314, 0481, 0482, 0086, 0118, 0137, 0200, 0204, 0207, 0399, 0096, 0098, 0146, 0210, 0220, 0249, 0011, 0093.
- Anjou XXIX (1345, local since this session) was read for the whole volume: 42 charters cited. `anjou.py` merged regest 44 into 43
  (header missed): no. 44 was cited by hand.
- cdc-11-0137: Anjou XXIX no. 44 doubts the charter (»egregius«, Medvevár in the ban's honour; known only from a transcript of 1377).
  Recorded as a summary doubt; not judged here.
- cdc-11-0193: the process of 5 Feb 1349 is quoted inside the later act of ≥16 Feb 1349, as Anjou XXIX no. 846 reads it; date confirmed.
- cdc-11-0249: the text has »feria quinta proxima post octauas … Mychaelis« (scan checked) = 13 Oct 1346; the edition has 12 Oct and
  Anjou XXX no. 739 reads »f. IV.« (11 Oct). Doubtful until the Pécs transcript of 16 Nov 1346 is read.
- cdc-11-0216: Anjou XXX nos. 242–243 and the Hungaricana record (DF 230398) support 29 March; left doubtful (see date_checks).
- cdc-11-0204: Stipišić–Šamšalović 1959 (D-IV-31) date it 12 June; the text's »beati Antoni abbatis« is 16 Jan 1346, and Anjou XXX
  no. 37 and the archive (DF 230402) give 16 Jan. Their 12 June is taken as a misreading (the project's conclusion). Anjou XXX places
  the land at Breznica.
- cdc-11-0118: Anjou XXVIII no. 657 calls the Kő chapter's report a draft. Novak 2011 identifies Zela, Benyn (Biednik/Bjelnik) and
  Trebozyl (Terbuzil/Trebočel): leads for the gazetteer, not yet weighed.
- novak2011: in n. 837 (XI/115) she has 9 Nov and 30 Nov for the CDC's 9 Sep and 30 Sep, and for XI/473 5 Dec for 5 Oct. Her months
  are taken as slips.
- anjou29, cdc-11-0159: Anjou's »Smič. XI. 178–179« is taken as a slip for pp. 209–210.
- ternovacz2019 is stored under the folder `elte_aoklt1340`. For XI/101 Smičiklas has 1343; the regnal year III gives 1344, which agrees
  with the project's correction.
- pajur2023, cdc-11-0095: he cites »CD XI, doc. 95, p. 170«; the charter is on pp. 129–130 (page taken as a slip).
- pajur2011, cdc-11-0132, and pavles2010, cdc-11-0250: the reference falls on a page where one charter ends and the next begins; the
  passage decided it (the project's reading; Pavleš is an OCR text).
- Gazetteer leads: Jakowzeredahel (Heller, Comitatus Zagrabiensis 28, snippet), Trebozyl/Benyn/Zela (Novak), Gradisca/Karasa (Csánki),
  Predisynch (Bösendorfer), Bikzad/Bykzad near Zelina (Pajur 2024).
- Not yet read, found by `cites.py` in works already cited: Halász 2009b, 115 page or number candidates for Vol. XI (OCR, ambiguous
  page/number); Škrinjar 2015, 41 candidates. These need the same passage-by-passage reading.
- cdc-11-0011: DF 233098 holds many Hungaricana records; the one for 9 Oct 1342 was not found among the first hits.
- Internet Archive: its full-text search ignores OR. From now on it is searched only for doubtful, papal and Dalmatian charters (user's decision).

## Vol. XI literature search, batch 3 (2026-12-23, 20 charters, 15 sites + topical)
Batch: 11-0486, 0107, 0116, 0125, 0148, 0149, 0173, 0179, 0182, 0183, 0185, 0190, 0191, 0199, 0219, 0225, 0226, 0233, 0237, 0240.
- cdc-11-0336 (from the Lučić research, artifact »Lučić's manuscript and the date of Mladen III's death«): the CDC's source, the
  Bullettino 4 (1881) print of Lučić's Split extracts, has the »1 martii« note on p. 119 between 26 April and 12 May; the March entries
  are on p. 103. The project reads 1 May 1348 (misread month); Karbić 2000 only says »wrong dating (to March)«. Kept as printed, flagged
  doubtful; the manuscript (NAS Split, OIL vol. 536, fol. 115'; HAZU copy Lucius XX-12, vol. 20, p. 58) is a user task.
- cdc-11-0334 (not checked further): its entries (21 Feb – 9 June 1348) are the same that the Bullettino prints as Split council
  decisions; its 21 Feb entry duplicates XI/333. The note of 23 Oct 1347 reads »nuptias sororis Comitis Mladini«, while Karbić (n. 478)
  cites fol. 114' for Mladen's own marriage.
- cdc-11-0486: the date is discussed by Karbić 1999 (1351), Antoljak 1962 (1351 or 1352), Jakšić 1998 (about August 1350); Šišić 1914
  and Klaić 1897 print it »about 1350«. Edition's date kept (date_checks). Šišić reads Podbursana as Podgrađe or Podbrđani (?), Jakšić as
  Podbrižane at Šopot near Benkovac: the gazetteer still has to get Podbrižane (`gazetteer.py`).
- Begonja 2017: »CD 11, str. 483, isp. 393 (1329.)« is really CD IX; »CD 11, str. 2, isp. 2« (St Silvester batutorum) does not match XI/2.
  Neither cited.
- Gunjača, Tiniensia: »O. c. str. 197« may be XI/149; unresolved, not cited.
- Antoljak 1962: page numbers counted from the PDF (first page = 55).
- Karbić 2000: his table gives XI/345 as 30 March; the text has »die vltimo exeunte mensis aprilis«: a slip.
- Heller 1978: the 1344 reading of XI/109 came from the OCR text.
- dujmovic2019, cdc-11-0027: he cites »CD XI, 38« (the page where XI/27 begins) and says Benedict and Beke bought Kaneuicha; the charter
  records a division. Matching to no. 27 is the project's reading.
- cdc-11-0183: Cucliça is indexed as Kukljica on Ugljan in the inventory of the Zadar commune's archive (2006, p. 410, snippet only).
  Gazetteer lead; the place stays doubtful until read.
- Pisk 2011b (Garić appendix) gives no sources: the matches to XI/50, 105, 148, 470 are the project's conclusion.
- Not cited, read: Gulin 2014 (chapters' seal privileges from 1371: no Vol. XI charter; local `gulin2014`, for Vol. XIV and later);
  Bećir 2022 review of Miljan (only the 1351 assembly, CD XII); Antonić 2021 and Pavleš 2022 (no Vol. XI charter).
- Leads not read (downloads to be asked, or not free): Numizmatikai Közlöny 54–55 (1955–56, REAL-J, XI/125); Karbić's doctoral
  thesis on the nobility of Zagreb county (dr.nsk.hr hrstud:961); Muzej Prigorja »Obrisi jednog vremena« (XI/182); Brkanić 2026
  Korođski thesis (local, already cited: run `cites.py` for Vol. XI); Katić 2020 (not local); Heller, Comitatus Posegaensis (1973),
  174 (XI/191, snippet); Arhivski vjesnik 9–12 (1967), 74 (Zelnycha, XI/240); Standl, »Grad Kalnik« (XI/237); Tkalčec 2018, Castrum
  Bene 21 (Veliki Kalnik, XI/237); Pisk 2015, Annales Universitatis Apulensis 19 (Garić's wealth, XI/148, 225); Trožić on Kamengrad
  (XI/219); Guldescu 1964, Antoljak 1980 (Pacta), Margalits (Horvát történelmi repertorium) on the Podbursana assembly (XI/486);
  Škrinjar 2015 (local, 41 candidates for Vol. XI, still to be read).
- Blocked this session: Google Scholar (robot check on the first query: all 20); Hungaricana archives and Library (504 Gateway
  Time-out: 16 and 14 charters); Internet Archive for XI/116 (search error). Retry with `searches.py blocked`.
- New this session: topical searches `serbian`, `bosnian`, `zadar`, `naples` (user's decision after the count of uncited charters).
  Vol. X and the earlier Vol. XI batches still have them to do. Also from that count: X/260 is logged as found (Marasović-Alujević
  2022, Ostojić 1964 II 402) but has no literature row.
- brkanic2026 read for Vol. XI with `cites.py`: the »new« hits (XI/52, 65–67, 387–388, 398–399, 431) are Fejér's CD XI, not Smičiklas,
  or the page range in n. 480 (»Smičiklas, CD XI, str. 508-570«, DL 4108), taken as a slip for 568–570 (XI/432, already cited). Nothing added.

### Vol. XI literature search, batch 4 (2026-12-23)
- cdc-11-0406: CDC XI prints 2 June 1349; Anjou LIII (Piti 2024) no. 238 gives 22 May 1369 from the original DL 34106 (edition
  Smič. XIV 183–184), Anjou XXXIII no. 401 keeps 1349 (Pozsony transcript of 1770, DL 34298). Probably one charter printed twice
  (XI and XIV). **Settled 2026-12-24:** XIV/128 is the same act from the same original, »LX-mo nono«: 22 May 1369.
- cdc-11-0326: »vigessimo secundo die ante festum natiuitatis domini« = 3 December (CDC, Mályusz) or 4 December (Anjou XXXI
  no. 1119), depending on whether Christmas is counted. `date_checks` doubtful; 3 December kept.
- cdc-11-0381 and 0326: Anjou XXXI/XXXIII list no original (»E.: –«) and mark the Budapest copies (DL 32761, 35191) as »Fk.«,
  while the CDC's tradition is »Original«. What the editors mean by »Fk.« has not been checked; tradition left as it is.
- Lučić 1974, n. 75: »SCD XI, 459« for Lastovo place names (Pasjeka, Laze, Kal) falls inside XI/347 (Zagreb, 1348): a misprint;
  not cited. Footnote numbers of Lučić are read from OCR.
- Lučić 1974 reads XI/317's »Na Pergoue Potpogagnichelmes« as »Na Prgovu pod poganji hom« (Prgovo field, eastern Lastovo):
  gazetteer lead for that place (still »?«).
- Ivančan 1904: the matches of his »1346 fassio« (Orssich register) to XI/243 and of his 1348 Zakrapina renunciation to XI/340
  are the project's identifications.
- Heller 1980/1980b/1978 rows for the whole of Vol. XI (cited this session): four notes on page or year slips (XI/27, 210, 268, 289).
- Leads not read: Tkalčić 1886 (Archdeacon John of Gorica) should be read in full for Vol. XI (only pp. 117–118 read, XI/268);
  Thallóczy, Jajca (1915), 286 (XI/406); Halász 2025 (Louis I's itinerary, XI/288–289); Pisk 2015 (Garić); Andrić 2008 (XI/288);
  Mályusz, LK 3 (1925), 101 (XI/381: seen in Anjou XXXIII) and LK 8 (1930), 70 (XI/326); Academia.edu leads in `searches.py todo` 27.
- Blocked this session: Google (CAPTCHA), Scholar (robot check), Bing (robot check): books, fullview, scholar, ceeol, researchgate,
  repositories and the topical zadar (267) and serbian (282, 317, 355) searches for all of batch 4. Retry with `searches.py blocked`.

### Vol. XI: citation-form test (2026-12-24)
- Leads seen in snippets or listings only, not read: Belaj, *Templari i ivanovci na zemlji svetoga Martina* (Academia.edu 6179536),
  »CD XI:352, dok. 268« on Prevlaka's 1347 boundaries (XI/268); Benyovsky Latin 2013, »Kuće obitelji Lučić u srednjovjekovnom
  Trogiru« (Academia.edu 3695662), »CD, XI., 444« (XI/336); Buturac 1984, »Popis župa zagrebačke biskupije 1334. i 1501.«
  (dizbi.hazu.hr, scan) for »CD XI 4« (XI/3) and »CD XI 352« (XI/268); Petrović 2021, *The Development of the Episcopal Office in
  Medieval Croatia-Dalmatia* (Academia.edu) for »CD XI 352/353«; Novak 1939 (JIČ, 58 n. 77, »Smičiklas, XI 419«, Miha Školar: fits
  the notary »Michael scolaris« of XI/317); Goldstein 1996, 36 (»CD XI, 380-381, 382-383«: XI/288–289); N. Klaić, Historijski zbornik
  11–12 (1960), 136 n. 80 (XI/289); Barle–Laszowski 1910, 383, Wippel 1963, 75, Kaj 1984, 62 (XI/251); Karácsonyi 1900, 73/87
  (XI/3); Klaić, Poviest Bosne (1882), 114, and Jurišić 1972, 12 (XI/269–270); Fine 1994, 340 (XI/288); Basaj 1987, 402 (XI/269);
  Dotto 2008, 123 (XI/355: the will may be edited there, which would be a newer edition to check under `volume-dates`).
- Rejected after reading, so that they are not picked up again: Halász 2009 »CD XI. 330« (charter no. 330, not page 330 = XI/251);
  Ostojić 1987 »CD XI 402« (a Zadar act of 1349: neither page 402 = XI/305 nor no. 402); Barbarić 2001 »CD XI 331, 437« (no. 331);
  Klápště 2007 »CD XI: 469« (Delekovec; not in XI/354–355); Hungarian »CD XI« references are Fejér.
- Ivšić 2015 dates XI/406 1349 after the CDC; the charter is doubtful (probably 1369), see batch 4 above.
- Pernjak–Smiljanić 2017 cites »CD, IX, 326 / 336 / 381« by charter number (inserts of XI/381): not yet cited for Vol. IX.
- Downloaded and read the same day (user's approval): Buturac 1984 (cited for XI/3, 268), Belaj (XI/268), Benyovsky Latin 2013
  (XI/336), Petrović 2021 (XI/269–270). Petrović's »CDC XI, 352-3, May 11, 1356« (five times) is CDC XII: rejected for XI/268.
  Belaj's year of publication is not on the PDF (literature.csv says n.d.). Belaj, 155, reports Ćuk 1942, 144, citing
  »CD XI:268, dok. 352« for the lepers' ford near Šćitarjevo and takes it for another document; it is probably XI/268 with page and
  number swapped (project's reading; Ćuk not seen). Belaj, 131, also cites »CD XI:564, dok. 429« (Paris's will, 1350): not checked.
- Buturac 1984 cites about 15 more Vol. XI places (»C. D. XI, 128, 240, 269, 332, 257, 353, 252–253, 588, 611, 528, 86, 529, 487, 493«),
  read from OCR in the session scratchpad (not kept); `cites.py` finds none, the PDF has no text layer. Some cannot be one
  charter's pages (»1350 … XI, 252, 588«): read each passage before citing.

### Obsidio Iadrensis (2007) and N. Klaić 1975, read for Vols IX–XI (2026-12-24)
- `obsidio2007` (OCR'd: its text layer is a broken font; printed page = PDF page − 4): 56 citations (IX 1, X 22, XI 33),
  every one matched to the charter by the person, office and date named. Most are the biographical notes (pp. 296–320) and the
  chronology of events (pp. 21–35). Rejected: the »Isto, dok. …« references after a CDC one on pp. 298 and 301 (XI 396, 411,
  422, 425–427, 437, 492; X 285, 410, 447, 680, 716) are Ljubić, *Listine* II–III (their pages do not fit the CDC);
  »X, dok. 6« is a date (»dok. 54, 6. 6. 1333«). Neighbours rejected by name: XI/9, 47, 78, 110, 211, 228, 257; X/18, 20, 22,
  37, 39, 79, 210, 279, 294, 299 (Franjo Jurjević is in X/300), 316, 425, 50, 53, 57, 90, 138, 442.
- Doubts: XI/247 is cited in a note on the possible authors of the chronicle without the person being clear in the OCR (Grisogonus
  de Zigalis?); XI/149: the editors say Louis confirmed to Budislav »the possessions of John son of George«, the charter speaks of
  his own hereditary lands (not checked further); XI/167: »Klokoč« is the editors' reading of Kolkatfeu.
- `cites.py` reads only the first page of a list »CD 10, str. 21, str. 23« / »str. 64, 122, 123«: X/21 and X/80 were found by hand.
  Fix the list parsing.
- `klaic1975`: the EPUB the user gave is *Povijest Hrvata u ranom srednjem vijeku* (1975), not *…u razvijenom srednjem vijeku*
  (todo 29). Two references, both cited (X/291 p. 391 n.; XI/486 p. 33 n.); the EPUB page files hold two printed pages each.
- `majnaric2021` (Specimina Nova 11, 2021, supplied by the user): cites CDC II and XIII only (»CDS XIII. nr. 54«) and DL 38492,
  38517, none in Vols VIII–XI. Added to literature.csv for later volumes (XIII onward); no charter rows.

### N. Klaić, Srednjovjekovna Bosna (1994), and the `cites.py --cited` candidates (2026-12-24)
- `klaic1994` (printed page = PDF page − 1; the text layer drops č/ć): 51 citations for Vols VIII–XI. Klaić often prints the wrong
  volume: »CD IX 236–240« is VIII/198; »CD IX« for X/249 and X/371–373; »CD IX 137–139« is XI/101. Each was matched by content.
  IX/243: she dates it 1329, the CDC 1326 (not judged; see `volume-dates`). IX/198: her page 242 vs the charter's 243. Her n. 54
  (IX/440) rejected: the passage is about another act. N. 69 (the Franciscans of Skradin, 1319) does not fit VIII/426: unresolved.
- Candidates from the fixed `cites.py --cited` sweep (155 new lines), read passage by passage: 44 cited (Kampuš 1993 28, Ostojić
  1987 5, Lučić 1974 4, Antoljak 1962 3, Hunyadi 2010 1, Lučić 1969 1, Novak 1954 1, Matijević 2008 1). Bogović 1988 (VIII/160–161)
  and Matijević (X/111, 153, 161, 391) were already cited. Most of the rest are the neighbouring charter on the same page.
- Kampuš 1993 writes page spans as lists (»CD XI, 16, 17« = pp. 16–17); the »no.« readings are wrong for him. His n. 80 gives
  28 December 1342 for XI/20 (the charter: 18 December). Rejected: XI/10, 12, 16, 17, 53, 55, 56, 61, 67, 70, 146, 194, 195, 263,
  285, 309, 311, 346, 374, 377, 378, 397, 412 and the other readings of his pages.
- Unresolved: Antoljak's »SCD X, 122« (n. 731, the place »…refschina«, 1333) matches no text; Lučić 1974's »SCD XI, 459« (Lastovo
  place names) is XI/347, a Zagreb act: probably a misprint; Ostojić's »CD X 79 i 81« (Miloš Vulkasić at the handover of Ston,
  1333): X/43 (p. 77) names »Milos Vlkazoch«, X/44 (p. 79) is the Cyrillic version, p. 81 is X/45 (Čazma): not cited; Ostojić's
  »CD X 333, 761« (Nicola de Scocilicha, 1337) and »CD XI 731« not found in the texts. Matijević's n. 37 (Voivode Thomas):
  p. 362 is X/270, where the voivode is not named in our text: not cited.

## Vol. XII, stage 1: text (2026-12-24)
- Dates for stage 2: date line and Summarium differ in 25 and 26 (»jula« / »iunii«), 225 (17 / 15 Aug.), 497 (»marta« /
  »maii«); 410 gives the year only (»1358. U Spljetu.«) while its text has »Die XIIII. mensis octobris«; 100 and 189 print
  »352«, »354« (read as 1352, 1354).
- Remarks whose closing bracket is not printed: 267 (»(Slijedi listina zagrebačkoga kaptola od 17. maja 1356.«) and 364
  (»(Slijedi listina kralja Andrije od godine 1210.«): moved to the footnotes as they stand.
- 258: two remarks in the footnotes, in the order the build writes them (the lower-case one first).
- 92: the parts of the source note are not quite in printed order.
- 219: the editor's »Slijedi pismo.« stays in the text before the Cyrillic letter.
- Cyrillic read as Latin letters (`non_latin.csv`): 46, 59, 205, 209, 219, 240, 245, 287, 288, 303, 304, 344. Check for
  newer editions (Porčić 2017, `porcic.py`) in stage 2.
- Capital Q read for Ç: 19 words (see the volume file), to be read on the scan sheets; 6 seen so far, all Ç.
- Scan sheets (2026-12-24): readings by agents, not proofread. 24 words still unreadable or not found; the Cyrillic charters'
  texts and footnotes were not put on sheets (4,426 flags open).
- Dates read by hand (stage 1, for stage 2): 125 »in festo beati Bonifacii pape« = 25 May (Boniface IV) as the edition
  dates it, but the edition's summary of no. 130 calls it »od 14. maja«; 494–495 dated 1356 by the edition, perhaps 1358
  (the reader's own inference: Gentilis de Calio, potestas of Split, otherwise 1357–1358; 495 repeats 409 of 1358); 463
  (»Data ultima augusti«) and 467 stored without a day, 409–410 without month and day; 256 »regni anno quintodecimo« one year
  too high for 18 April 1356; 327 »secundo die post festum omnium sanctorum« 2 or 3 November; 19–20 dated by the day of showing.

## Vol. XII, stage 2: dates and apparatus (2026-12-24)
Settled in `date_checks.csv` (52 rows: 18 corrected, 27 confirmed, 7 doubtful); 26 overrides; 90 links; 88 Hungaricana rows.
- **Doubtful dates:** XII/10 (the duke's »septimo kalendas aprilis«, 26 March, is a day before the queen's charter of 27 March it
  confirms; edition and archive 28 March; stored without a day); 240 (Tsar Uroš, January 6864 = 1356, indiction 10 = 1357; Porčić
  leans to 1357); 257 (Kercselich's excerpt gives IV. idus maii; the edition's 22 April is not in the text, Fejér not looked at);
  283 (»duodecimo die termini«, term 31 Oct. 1356: 11 or 12 Nov.; edition 14 Nov.; our count); 327 (2 or 3 Nov. 1357);
  494, 495 (probably 1358: Gentilis de Calio as potestas of Split, Split Venetian in 1356, 495 = the first instruction of 409;
  our inference).
- **Unsettled within confirmed rows:** 60, the authentication »MCCCLVII, indictione quarta, die XX augusti« does not hold together;
  3 and 268 carry indictions one off (the edition marks them).
- **Our observations, not the authors':** 240's »10« is the indiction misread as a day (Porčić reads »и(ндикьть) .і.«); Porčić's
  remark that 287's month line has an indiction does not fit (it has none).
- **Hungaricana:** 279 (DL 4663) not found: the DL holds a charter of Bishop John of Veszprém, 1357. 246's DL is 4596, not 4569
  (probable). DL 431 (269, 296): one record has »Béla IV 1256-06-12, transcript 1357« (Louis I's confirmation of 1356 under the
  wrong king?), the chapter's transcript is dated 9 April 1356; both linked as probable. 277: archive »original«, edition
  »17th-century copy«. 200: the archive files it in a confirmation of 1367 (DL 33603) and again under DL 33604.
- **Edition's notes that disagree with the charters they cite:** 23 (13 / 10 Sept. 1317), 51 (summary dates the division by
  the king's order), 122 (»3 June 1350« for 1353), 130 (»14 May« = 125 of 25 May), 203 (»27 December« = 158 of 27 Nov.), 222
  (»25 Nov. 1328« = IX/351 of 25 Oct.), 224 (»19 July 1345« = XI/167 of 20 July), 246 (ban Nicholas for ban Stephen), 254
  (Ladislaus 1279 for Duke Coloman), 328 (»8 April« = 256 of 18 April), X/71's note (»21 March 1352« = XII/58 of 25 March).

## Vol. XII, stage 3: readings (2026-12-24)
Seven `charter-reader` agents (Sonnet) read 491 charters; the eight from newer editions were read by hand (Porčić 2017: 59, 209,
240, 245, 287, 303, 304; Halász–Miljan 2014: 235). 499 summaries, 103 with a doubt (78 of them about the editor's regest). All
summaries are `machine`, unreviewed, not reread against the Latin.
- **Editor's regest against the text (readers' judgement, kept in the doubt fields):** 3 (seller Joachinus, not Jakob), 41 (Peter
  Paharos, not Paul), 87 (Benedict and Nicholas sell to the ban; the editor has the ban recognising their parts), 89 (grain, not
  salt), 94 (Stephen son of Peter of Gorbonok), 135 (only the parcels between Kysffalud and Komar), 144 (Mike son of Matthew), 146
  (Gregory son of Curiac of Krbava and Budislaus Ugrin), 246 (Ban Stephen), 248 (daughters, not sisters), 251 (Innocent VI copies
  John XXII's order), 256, 261, 262, 273 (estates not in the text), 274 (a new grant), 289 (Ugolinus is archbishop of Split), 294,
  309, 310, 323 (pallium, not residence), 330 (castellan Stephen son of Andrew), 331 (Emeric of Vodica; vicar of Slavonia), 347 (a
  notarial report of an investiture), 354 (the sale is undone), 360 and 492 (Count Dujam of Blagay, not »Babonić«), 381 (Gregory;
  Byglane), 393 (Béla without a number; the editor's »Béla III« with 1242), 408, 412, 414 (lead, debts, news from Slavonia), 426
  (half the grazing for three years), 449 and 452 (addressee and bans not named in the text), 457 (Marin de Goce), 490 (Templars
  and Hospitallers).
- **Read from the editor only:** the Cyrillic 46, 205, 219, 288, 344 (OCR unreadable; summaries say »according to the editor«).
- **Forms by our reading** (rule from the regest overridden): Confirmation 5, 53, 62, 128, 153, 179, 286, 324, 408; Transcript 83,
  111, 133, 140, 180, 425; New act 11, 37, 86, 208, 211, 250, 274, 346. Issuers by hand: 189, 340 (town), 288 (Vojislav), 369
  (the petitioning cardinal, as for supplications in XI), 394–395 (the barons' commissioners).
- **Places:** Kw = Kő (Banoštor), 309, 317, 335, doubtful; Athyna = Voćin after Engel (129, 171), doubtful; Koztanycha =
  Hrvatska Kostajnica (33, 65) and Komogoy = Komogovina (65, 68), doubtful; Nog Kemluk = Kalnik (96), doubtful; Blagay = Blagaj
  on the Korana (54, 232, 420, 425). Places of writing by name only (doubtful): 73 Torda, 116/121 Gora (Petrinja), 181 Ivanić, 188
  Cazin, 228 Visoko, 250 Neretva (Drijeva?), 307 Pont-de-Sorgues (Avignon), 344 Bobovac, 416 Brinje, 430 »U Željeznom« as Vasvár,
  444 »Cesonu« as Cesena. Pag's acts (61, 76, 89, 108, 151) are mapped to the island. Not mapped: 94, 173, 316, 394, 395, 414.
- **Prices:** 54 rows. Left out: 62 (salt prices per hundred modii) and 426 (a lease of grazing rights). 361's sum is damaged.
- **Cited documents:** 237 reported; none of the dated ones is in the database (matched by date and checked), so no new links.

## Vol. XII, stage 5: publication (2026-12-24)
Site built with all 499 charters; checks passed. Still open from earlier stages: doubtful dates 10, 240, 257, 283, 327, 443, 494,
495 (495/409 stays in the build's double-printing list); 32's place of writing; 279's DL record; 593 place mentions; places of
writing of 94, 173, 316, 394, 395, 414; the Cyrillic 46, 205, 219, 288, 344 read from the editor only.

## Vol. XIII, stage 1: text (2026-12-24)
- Dates for stage 2: 322 (Summarium 1364, date line 1365), 409 (Summarium »26. augusti«, date line 26 October), 76 (text
  »sexto decimo … februarii«, date line 19 February). Read by hand and differing from the edition: 87 (text 21 May, edition
  21 April by its footnote), 160 (April 1362 by »instantis mensis aprilis«, stored 7 May), 299 and 300 (to doge Giovanni
  Dolfin, d. 1361: 1358–1360 rather than »about 1364«; the reader's inference). Doubts: 143 (weekday does not fit), 186, 295,
  407 (indiction from 1 January), 287 (»Liber reformationum g. 1362«, stored 1364). Also 23 »differs« from the program.
- Non-Latin, not checked (`non_latin.csv`): 180, 287 Cyrillic; 113, 271 Glagolitic endorsements. Look for newer editions of
  180 and 287 (Porčić 2017, `porcic.py`) in stage 2.
- 405: a few words after »tactis« printed with broken type (»[concessionibus?] iux[ta]«, my guess), left unreadable.
- Scan sheets: readings by agents, not proofread; 27 words unreadable and 18 not found on the scan, still flagged.
- Moved remarks: 113, 160 and six »(Signum not.)« stood at the head of the source note; they are now in the footnotes.


## Vol. XIII, stage 2: dates and apparatus (2026-12-24)
Settled in `date_checks.csv` (51 rows: 7 corrected, 35 confirmed, 9 doubtful); 9 overrides; 63 links; 87 Hungaricana rows; 4 newer texts.
- **Doubtful dates:** 10 (settled in Vol. XIV, stage 2: 1360); 160 (»die XI. instantis
  mensis aprilis«: written in April, edition 7 May); 219 (»in festo beate Magdalene virginis et martiris«: 22 July, edition 13 July =
  Margaret; our reading of the edition's choice); 246, 303 (Zadar incarnation years whose indiction fits the same modern year: 1364/
  1365, 1365/1366); 250 (V kal. mart. 1364, leap year: 25 or 26 Feb.; archive and XI/170's note 27 Feb.); 283 (»deposicionis
  s. regis Ladizlai«: 27 June or 29 July, edition 27 July); 299, 300 (letters of the ban to Doge Giovanni Dolfin, d. 12 July 1361:
  23 Dec. 1358–1360, not »about 1364«; our conclusion, stored 1358); 314 (Nin, 1364 with indiction III = 1365).
- **Our reckonings that change the edition:** 101 (Dopsa, 20 June 1361), 399 (20 Aug. 1366), 419 (19 Nov. 1366, the archive agrees),
  376 (8 Apr. 1366, Visegrád). 125 follows Popić–Bećir (23 Nov. 1361); 30 follows the edition's own note to 333 (1365).
- **Hungaricana:** misprinted DLs in the edition: 115 (33608), 146 (33912, probable: no record of the 1362 transcript), 257 (35231),
  358's note (33749). 10 probable (no record of 1360). Archive dates the clauses refute: 44, 152, 202, 316, 332 (Sixtus I), 386.
  302: archive »original«, edition »15th-century forgery«. 198: the archive gives the 1239 act to Coloman of Halych, the edition
  to Béla. DL 34639 (1397 transcript of 423) not looked up. In DL 33742 the archive dates the confirmation clause 17 Dec. 1363,
  the edition 1364; DL 33749's Rozgonyi transcript is 24 Apr. 1410 there (the edition: 21 Apr. 1410 and »24 Apr. 1450«).
- **Newer editions:** 125's Popić–Bećir text adds »omni sero«, »tota nocte«, the gate of St Nicholas, and has the fine paid to the
  commune (CDC: »comiti«). 130's »Lode Iohannis« (CDC »Sode«) is probably the Lodouichus Iohannis of 125 (the agent's suggestion).
  180: the CDC's Cyrillic was not compared word by word (its OCR is unreadable); compared by eye on the scan.
- **Links:** 195 → 189 by elimination. Editorial cross-references (»vidi listinu … glede imena«) are not links.

## Vol. XIII, stage 3: readings (2026-12-24)
Six `charter-reader` agents (Sonnet, about 1.12M tokens) read 421 charters; the four from newer editions were read by hand (125,
130 Popić–Bećir 2022; 145 Halász–Miljan 2014; 180 Porčić 2017). 425 summaries, 42 with a doubt. All are `machine`, unreviewed.
- **Editor's regest against the text (readers' judgement, kept in the doubt fields; 212, 237, 349 checked on the Latin by me):** 14,
  55, 388 (gold florins, not ducats), 30 and 333 (four pounds a month; a farm, not a serf), 79 (no date 1346 in the text), 101 (John
  son of Arnold), 136 (three Ragusans), 165 (an order to the count of Klis), 172 (John »de Nona«), 212 (Urban V, not VI), 237 (St
  Nicholas of Bari, not Bar), 246 (25 gold ducats, not pounds of gold), 247 (»patruus«), 291 (Prior Florian of St Saviour near
  Senj), 293 (the bishop's deputy), 319 (1500 florins, not marks), 321 (a cession of rights for 70 ducats), 349 (Melada = Molat,
  not Mljet), 351 (lender not named), 352 (breaks off; not clearly a sale), 378 (archbishop of Zadar), 382 (Saints Simon and Jude,
  28 Oct.), 402 (Count Lack son of Bulcuzlo), 410 (Mafeus son of John; Chnes uartal), 416 (the duke is not named).
- **Read from the editor only:** 287 (Cyrillic, OCR unreadable); 253's addressee inferred.
- **Places of writing:** XIII's date lines add the Latin form in brackets and name foreign places in the nominative; the parser now
  reads them (381 of 425 mapped). By name only, doubtful: 84 Somogyvár (the convent of St Giles; the edition's »(Sümeg)« taken as an
  error), 101 Dopsa = Dapsa near Irig (Engel), 224–225 Lipche = Zólyomlipcse (the king's hunting place), 395 Lippa = Lipova. Not
  mapped: Kazara/Kozara (4, 356; Sana county), Galas (72), Zakol (218), Gerencher (282), by the Sana (219).
- **Places named:** 816 mentions, 392 linked; about 340 names still unidentified (small Slavonian estates mostly; Engel not gone
  through). Doubtful by name: Rogovo (5, 149), Lecce (26), Trilj (62), Sava (95, 96), Krupa (131), Kovin (136), Silba (264, »insula
  Seruiae«), Udbina (271), Pastimano = Pašman (23), Zanabor = Samobor (52), Glaunicha, Dubicha, Kassyna, Gostouych as in VIII–XII.
- **Categories:** 43 confirmations and transcripts were left at »Confirmation or transcript«; the underlying act set for 19, form
  »Confirmation« for 25 (the regest rule had »New act«), »Transcript« for 326, 416; 24 stay (inserted text not printed or not
  described). Issuers by hand: council notes 137, 166, 191, 213, 351, 421 and 287 (town); 76, 411 unclassified. 393 (the papal
  chamberlain's receipt) kept under the pope.
- **Prices:** 49 rows (145 by hand). 284's sum is XII/83's sale, quoted, so not repeated; 031 doubtful (an earlier sale price beside a
  redemption debt); 026 is the whole price of the wheat (the receipt is for the balance); 392 totalled (44 modii at 8 grossi).
- **Cited documents:** 186 reported; three are charters we hold: 194 → XII/434, 284 → XII/83, 246 → 194. The rest are not in the database.

### Blind second reading, Vol. XIII (2026-12-24)
50 charters of Vol. XIII (`second_reading.py prepare --volume 13`), read by a fresh agent from the Latin and the source notes only
(about 139k tokens). Agreement between two machine readings, **not** accuracy.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 38 | 3 | 9 |
| issuer | 47 | 3 | 0 |
| action | 45 | 5 | 0 |
| form | 50 | 0 | 0 |
| text rests on | 43 | 7 | 0 |
| archive | 44 | 5 | 1 |
| prices | 5 charters | 0 | 0 |

Summaries agreed in substance in 47 of 50 (178 and 281 were ours at fault; 287 is Cyrillic, which the reader could not read). Places of
writing, places named and links compared by eye. The nine dates the reader left empty have no year in the text (Dubrovnik register
entries 110, 214, 229, 281; Lucius's undated Trogir notes 165, 166, 171, 213) or no readable text (287): ours follow the edition.

Settled against the text:
- **Archive and tradition rules (`classify.py`, every volume; 35 values changed, each read):** »arkivu grof. Begna« lost to the »Other«
  rule (its lookahead stopped at the full stop of »grof.«): 10-0460, 11-0077, 11-0303, 12-0061, 12-0185, 12-0426, 13-0102, 13-0132
  (»grofa Begne«), 13-0301, 13-0303, 13-0392 to Posedarje, 13-0404 to Körmend. »arkivu nadbiskupije zagrebačke« is Zagreb (08-0206,
  08-0207, 09-0291, 13-0057); »arkivu « Zadru« (OCR) is Zadar (13-0248). »Liber reformationum« is a register (13-0287). »prepisao« marks a
  copy: 08-0136 (Pray), 11-0393 (Tkalčić), 11-0456 (Véghely), 12-0003 (Fermendžin), 12-0005 (Nagy), 13-0371, 13-0372, 13-0380
  (Kukuljević from Ferić's papers), and acts kept in a later transcript »kako ga prepisao …« (10-0236, 12-0027, 13-0424; Original
  before). »Lucio Notae fol.« is Lucius's manuscript notes: 13-0164, 165, 166, 171, 421 (From a manuscript book).
- **Dates.** XIII/254 corrected to 15 March 1364: the protocol reads »die quinto decimo mensis marcii« (scan), the edition's 5 March is
  a slip (its footnote claims the protocol); the crier's announcement is of 16 March. XIII/154 flagged doubtful: year 1362 and
  indiction XV against »Urbani … pape quinti anno primo« (Urban V crowned November 1362), so possibly 5 April 1363 (project's own
  reading). XIII/132 had lost its year (an override row with a date line but no year); set to 1361, and `validate.py` now reports such
  rows.
- **Summaries** corrected in both languages: XIII/178 (fines at half the Dubrovnik rate, not half the fines; the men of Dubrava and
  west of it; meetings with the count of Ston for the safety of Pelješac), XIII/281 (»quattro millia quinquade vino«: the measure is
  not quintals and is not identified; doubt noted), XIII/422 (the portion lies by the river Kyskonzka; place mention added). XIII/132:
  doubt added (ten pounds, later »decem octo«).

Kept as they were (judgement calls): XIII/250 (25 Feb.; already doubtful); issuers 32 (the petitioner, as most supplications in
VIII–XIII), 154 (the chapter; bishop and chapter act together), 287 (town, from the editor); acts 110 (instructions to an envoy as an
order), 165, 166 (Lucius's council notes as order and letter), 289 (a declaration on possession), 302 (forgery: the inserted grant is
not printed); 302's tradition stays unknown (a 15th-century pseudo-original); 380 stays »Other« (Ferić's papers). »Origin« mentions
such as 22 »Pechiar« and 63 »Kirini« stay as recorded (doubtful).

**Open**
- XIII/154's year; the measure »quinquade« in 281.

## Vol. XIII, stage 5: publication (2026-12-24)
Site built with all 425 charters; checks passed (problems list unchanged: XII/495–409). Still open from earlier stages: doubtful dates
10, 154, 160, 219, 246, 250, 283, 299, 300, 303 (year), 314; about 340 place names; 44 places of writing unmapped; »quinquade« (281);
the non-Latin 113, 271 (Glagolitic endorsements) and 287 (Cyrillic) not checked.

## Vol. XIV, stage 1: text (2026-12-24)
- **157**: the page prints »Anno dom. M CCC. LXIIII; indictione prima, die XVIII. novembris« under the heading 1369. Indiction 1 is 1363, so year
  and indiction disagree with each other and with the edition. For stage 2.
- **258**: text »Die XX. madii«, heading 22 May. **208**: register heading »Die VIII. septembris«, edition 9 September; the date in the
  Cyrillic letter is not read. For stage 2.
- **199**: the year has lost its M in print (»domini ° CCC°.LXX°.«); 16 July 1370 fits the weekday.
- 328, 355, 426: the indiction fits only if counted from 1 January.
- 5, 24, 70, 84, 95, 108, 155, 157, 178, 208, 429: Cyrillic, garbled by the OCR, not checked.
- 23 words unreadable on the scan sheets and 23 not found on the scan (still flagged, except the few settled by hand afterwards); 205
  »Quppana« and 282 »Qugno« may be Ç.
- 37 half-words were joined with a second half that was not itself seen on the sheet.
- 14/37 and 13/93 »dilecti!«: raw OCR, not checked on the scan.
- XI/233 and 234: the first line of a page had been lost and is restored.

## Vol. XIV, stage 2: dates and apparatus (2026-12-24)
Settled in `date_checks.csv` (46 rows: 15 corrected, 25 confirmed, 6 doubtful); 17 overrides; 84 links; 72 Hungaricana rows; 8 newer texts.
- **Doubtful dates:** 78 (Zadar, Sunday 13 March: the weekday fits neither 1367 nor 1368); 143 (25th day of a report term: 27 June or 4 July
  1369, text damaged); 157 (register: 1364, indiction I; edition 1369); 208 (register 8, edition 9 Sept.); 221 (»5. nonas(!) ianuarii« 1371,
  regnal year 29 = 1370, no Polish title: January 1370?); 258 (text 20, heading 22 May).
- **Our conclusions that change the edition:** 433 (31 Dec. 1372: Christmas style and indiction XI agree; if the notary began the year on
  1 January it would be 1373), 390 (2 Apr. 1373: mid-Lent is the Wednesday), 319 (22 Aug. 1372; the archive has 21), 8 (29 Apr. 1367; the
  archive has 15 Apr., as the edition), 96. 197, 363 and 435 agree with the archive, 300 with Halász–Miljan.
- **King Louis's regnal years:** 26 of 28 charters of 1 Jan.–20 July in XI–XIV count 1342 as year 1; XIII/66 and XIV/221 do not. XIII/10
  changed from doubtful to confirmed. Own finding; no literature looked up for it.
- **Hungaricana:** archive dates the clauses refute: 128, 256, 322, 382. 211: the archive names Szécsi, the edition the king (probable).
  159: two records of the same date. 49: the archive dates the two charters copied 1320 and 1270 in one DL, 1325 and 1273 in DL 35153.
  The Óvári regesta pages were not opened.
- **Links:** 345 → 18: the copy dates the charter 1 Oct. 1367, the original 14 May (perhaps »apparicionis« dropped out). 281 → 272 doubtful.
- **Slips of the edition's notes:** 280 (copy of 1379, not 1371), 346 (28 May, not 4 June 1370), 88 (1368), 165 (1275, not 1375), 17.
- **195:** the letter goes to the vicar of Senj and the admiral, not to the people of Trogir (address in Popić–Bećir). For stage 3.

## Vol. XIV, stage 3: readings (2026-12-24)
- **Editor's summaries that the text contradicts** (108 charters have a doubt in `summaries_vol14.csv`), among them: 11 (who gives up Saulfelde), 82
  (a single delivery of 500 ducats), 89 (Ratac near Bar, not Rab), 195 (addressee), 308 (100 ducats, not 500), 316 (for life, not a sale), 371 (Čazma chapter),
  391 and 401 (revenues leased, not seized).
- **133:** printed »Wachiensis« (Vác), taken as Bač, as the editor does.
- **Places of writing taken with doubt:** 70 Lezhë, 101 and 142 Zólyomlipcse, 116 Gerencsér in the Vértes, 134 Tkon, 178 Makedonski Brod, 307 Rača near
  Bjelovar (Engel), 361 Ipolydamásd. 98, 100, 107: Montefiascone, where the edition's heading has Montfaucon.
- **Identifications resting on Engel, doubtful:** Poduinya and Mocricha (Podvinje and Mokrice Miholečke, close to each other), Orbona (Obrovnica),
  Desnycha (Dišnik), Racha (360). Velyke = Velika near Požega.
- **Sums not entered in `prices.csv`:** 23 (a claim for debt), 66 (»marks of gold« in an unreliable regest), 128 (= XI/406), 182–184 and the second sum
  of 154 (quoted older sales), 269 (older pledge), 310 (tithe arrears), 316 (yearly rent).
- 424 → 356: the same suit, link doubtful. 240: the two royal privileges for Izmina were not looked for further.

### Blind second reading, Vol. XIV (2026-12-24)
50 charters of Vol. XIV (`second_reading.py prepare --volume 14`), read by a fresh agent from the Latin and the source notes only
(about 137k tokens). Agreement between two machine readings, **not** accuracy. The counts are from before the corrections below.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 45 | 2 | 3 |
| issuer | 49 | 1 | 0 |
| action | 34 | 16 | 0 |
| form | 50 | 0 | 0 |
| text rests on | 45 | 5 | 0 |
| archive | 50 | 0 | 0 |
| prices | 2 charters | 1 | 0 |

No date contradicts ours: 214 and 250 lack the day in the text, 287, 404 and 411 (Lucius's notes) have no date; ours follow the edition.
Summaries agreed in substance in 48 of 50. Places of writing, places named and links compared by eye.

Settled against the text:
- **Summaries** corrected in both languages: XIV/102 (we had the land pass to Budislav if unredeemed; the text has it stay with him by
  exchange once the 42 ducats are repaid, for equal land at Chichauag or Srigiach, at Butcho's choice; the clause is damaged) and XIV/422 (the boundaries could not
  be set, as the parties showed different ones; the editor's summary says they were. Doubt added).
- **Acts:** 206 (report of an installation) to Boundaries or possession, as most such reports; 429 (Balšić swears friendship) to
  Agreement or oath, as 108.
- **Price** added: 154, 77 pounds, the sale of 29 October 1363 quoted in the charter. **Place** added: 171 »I.ohanych(!)«, doubtful.
- **Tradition rules (`classify.py`, every volume; 34 values changed, each read):** Lucius's »Note chronologiche« count as his manuscript
  notes, like »Notae Joannis Lucii«: 09-0087, 10-0182, 11-0336, 0348, 0486, 12-0044, 0056, 0189, 0285, 0364, 0389, 13-0137, 0213, 0351,
  14-0172, 0237, 0239, 0362, 0377, 0387, 0393, 0394, 0411 (where his printed Memorie is cited too, as 11-0329, 11-0334 and 14-0032, the
  text stays »From a printed work«). A leaf or page of the Policorion itself (14-0135 to 0138) and Hevenesi's volumes (14-0133) are
  manuscript books; »Capitoli del comun di Firenze« (13-0305, 14-0097) is a register (our judgement; the reader chose manuscript book).
  »Iz izvorne listine« and »Iz originalne osude« mark a text kept in a later act: 11-0207, 12-0159, 12-0412. »Far lati« (OCR) is
  Farlati: 14-0218, and the edition label of 08-0193, 08-0458, 09-0289, 11-0094, 14-0100, 14-0218.

Kept as they were (judgement calls): mandates classed by what they order (32, 242, 246, 247, 265, 368, 380); 62, 97 and 224; transcripts
whose inserted charter we hold keep its act (49, 290, 322, 382; the reader did not see the inserted text); 135's issuer (the monastery
whose cartulary it is). 382: mid-Lent counted from the Wednesday, as in `volume-dates`.

**Open**
- 178 and 429 (Cyrillic): the reader made out more (Queen Alena, the envoys, tolls and tribute) from garbled OCR. Not taken over; needs a
  newer edition or the scan.

## Vol. XV, stage 1: text (2026-12-24)
- 47: the heading is printed 1347; stored as 1374 (Summarium, place in the volume, Lucius p. 300).
- 229: heading 22 October 1377, Summarium 21 October: for stage 2.
- 17, 77, 116, 168: Cyrillic, OCR unreliable, not to be published as checked.
- 85: no source under the charter; taken from the Errata corrige (p. 569).
- 17 dates differ from their dating clause, 15 in `data/review/dates_vol15.csv` and 51 and 134 found by hand; none judged yet.
- 165 and 167: one charter printed twice (Errata corrige), 7 and 14 October 1376; the editor prefers 14 October.
- 8 words outside the Cyrillic charters still doubtful: 75, 102, 128, 177, 213, 219, 228, 261.
- Ten misprints replaced after the edition's errata: 5, 12, 13, 35, 58, 135, 137, 170, 195, 223.

## Vol. XV, stage 2: dates and apparatus (2026-12-24)
Settled in `date_checks.csv` (24 rows: 12 corrected, 10 confirmed, 2 doubtful); 81 links; 3 newer texts; 49 Hungaricana records.
- **Doubtful dates:** 30 (»secundo dominico pentecostes« 1374: 4 June, as the edition, or 28 May); 244 (Wednesday 16 or Thursday 17 December 1377: the
  weekday is abbreviated on the original, DL 67928).
- **3:** the archive has 24 January 1375; the original reads 1374. The day is an abbreviated »decimo« (22 January), read on a black-and-white photograph.
- **Source notes the archive contradicts:** 12 (transcript 1537, edition 1573) and 199 (transcript of the Požega chapter, 12 March 1419; edition: Buda
  chapter, 23 February). Not checked on the photographs.
- **Our conclusions that change the edition:** 183 (1372: the text, and William bishop of Pécs, whose successor Valentine is named on 28 Feb. 1376);
  16 and 262 (mid-Lent is the Wednesday; 16 then falls on Palm Sunday); 165 (as the edition's own errata).
- **164:** Bećir 2022 dates it 7 Sept. 1376, the day of the will; kept at 2 Oct., when it was opened and the instrument drawn up.
- **228:** indiction XIV does not fit 1377, but the judges are those of 1377 (Bećir 2022).
- **302 and 306:** the edition dates the same order 12 and 5 November 1378 (feast of St Emeric on 5 or 4 November).
- **King Louis's regnal years:** 135 and 281 also count 1342 as year 1: now 28 of 30 charters. 235, a forgery, is not counted.
- **Links not made:** VIII/116 says it comes from Ban Zudor's confirmation of 15 Sept. 1376, but the edition does not list it among the eight of 161.

## Vol. XV, stage 3: readings (2026-12-25)
- **Editor's summaries that the text contradicts** (49 charters have a doubt in `summaries_vol15.csv`), among them: 11 (convent in Zadar, not Šibenik), 22
  (a pledge, not a sale), 55 (140 ducats, not 100), 85, 89 (a gift revoked), 90, 93 (plaintiff), 100 (buyer), 107 (4 pensae, not marks), 125, 152, 176,
  181, 252 (Dominicans, not Paulines), 254 (a sale), 265 (1015 pounds, not 1500), 308 (a debt, not tithes).
- **Identifications resting on Engel**, all but Dobra Kuća (288, 309) doubtful: Orbona/Orboua (Vrbova), Twerdygh (Staro Petrovo Selo), Crauaryna,
  Jurketynch, Bzenicha, Dobrakwghia, Kamaricha and Gradpataka (Komorica, Ratkovica), Gragena, Budrouch, Sopploncha.
- **34, Orbona:** read as Orboua because it stands beside Twerdyth; in earlier volumes Orbona was taken as Obrovnica. Both doubtful.
- **Our conclusions:** 90 was written at Straßburg in Carinthia, the castle of the bishops of Gurk, not Strasbourg; Cuchauera (117) is Suhovare, as
  Suhouara (128); Pleza (209) is Pleso by Velika Gorica.
- **Places of writing taken with doubt:** 47 and 57 (Zadar), 309 (Pakrac). Not identified: 23, 30, 178, 219.
- **Zvonigrad (176):** not mapped, no reliable coordinates found. **Varhel (160):** not identified.
- **Sums not entered in `prices.csv`:** 3 (older pledge), 87 (repayment), 118 and 134 (older pledges of Rauen), 141 (= 134), 158 (earlier pledge of 16 marks),
  166 (sale of 1373, cancelled), 175 (wine sold in 1368–1369), 178 and 182 (a loan), 276 (older exchange), 305 (yearly rent).
- **Florence** is in the place list twice (pl-0065 and pl-1285); not merged.

### Blind second reading, Vol. XV (2026-12-25)
50 charters of Vol. XV (`second_reading.py prepare --volume 15`), read by a fresh agent from the Latin and the source notes only
(about 140k tokens). Agreement between two machine readings, **not** accuracy. The counts are from before the corrections below.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 43 | 0 | 7 |
| issuer | 48 | 2 | 0 |
| action | 44 | 6 | 0 |
| form | 49 | 1 | 0 |
| text rests on | 48 | 2 | 0 |
| archive | 48 | 2 | 0 |
| prices | 7 charters | 3 | 0 |

The seven dates the reader could not give (25, 57, 120, 154, 206, 242, 246) have no year, or no date at all, in the text; ours follow the edition.
Summaries, places of writing, places named and links were compared by eye.

Settled against the text:
- **Summaries** corrected in both languages. Wrong: XV/120 (the council's envoys treat *with* the duke, the duchess and Count Peter about the Vlachs,
  not with the Vlachs; the loggia was missing) and XV/214 (the 61 florins were owed *to* Peter of Jubauez, by the late Toman; the English could be read
  the other way). Unclear or incomplete: 217 (what was agreed, the two terms), 225 (a third serf carried off), 287 (the quarter is the daughter's
  quarter), 289 (the note on the back names the land Wratina).
- **Issuer:** 206 to Town or commune: the act is before the town court, as acts before a chapter count as the chapter's. **Form:** 217 to Confirmation.
- **Source rules (`classify.py`, every volume; 16 values changed, each read):** »Prepisao D. Véghely« and the like name the modern scholar who read
  an original, so the text rests on the original: 11-0456, 12-0005, 15-0165. »Regesta samostana« is a manuscript book: 15-0246. Archives no longer
  unknown: 10-0322, 11-0215, 12-0424, 13-0403, 15-0165 (Other), 13-0084, 13-0261, 13-0359, 15-0041 (Zagreb), 13-0194, 13-0226 (Zadar),
  15-0033 (Budapest). For 13-0084 and 15-0041 »the chapter's archive« is taken as Zagreb's because Tkalčić copied or printed them.

Kept as they were (judgement calls): the acts of 87, 166, 265 and 287; 281 and 290 (the inserted charter is in the database and gives the act; the
reader did not see it); 246's issuer (the will was made before the chapter and issued by its provost); 217's archive (the note cites only
Theiner); 42 (Sorgues, mapped on Avignon as in earlier volumes). Sums still not entered: 87 and 166 (see stage 3) and 135 (200 marks, a purchase
confirmed in 1215).

## Vol. XVI text (2026-12-25)
- Strong flags left: the misprinted year of 60 (the 37 for charters printed without their text were closed in stage 5). Weak flags, 6,538 words: not looked at.
- ç is read as c by both OCR models; only words with a strong flag were checked for it on the scan.
- 331 »Figacolo« (perhaps »Figaçolo«): a cedilla could not be made out on the scan. 77 »plancam«: the c is closed and looks like o.
- Doubtful dates for stage 2 are listed in `docs/volumes/cdc_vol16_1379-1385.md`.

## Vol. XVI, stage 2: dates and apparatus (2026-12-25)
Settled in `date_checks.csv` (49 rows: 23 corrected, 19 confirmed, 7 doubtful); 113 links; 20 Hungaricana records.
- **Doubtful dates:** 64 (23 March 1379 or 1380: year and indiction disagree); 71 (»concussio ovorum« 1380: 7 or 14 April); 96 (dated 20 June 1380, but reports
  acts of 4 July); 353 (no year of Urban VI fits the weekday); 357 (end of the year lost); 421 (no year); 429 (month missing; text XVI, heading 26).
- **Our conclusions that change the edition's year:** 60 (1381, same Venetian fleet as 144 and 151), 204 and 296 (Urban VI's fifth year), 345 (May 1383),
  380 (1384, the ban in office).
- **Heading against text, text followed without a second witness:** 143, 248, 348, 405. In 360 the archive's abstract proved the heading right and the text misprinted.
- **Mid-Lent again counted from the Sunday:** 65 and 229. **St Thomas »bishop and martyr« taken for the Apostle:** 201 and 202 (the Hungarian archive agrees with 30 December).
- **King Louis's regnal years:** 210 (13 January 1382) and 243 (19 July 1382), both year 41, also count 1342 as year 1.
- **Doubtful links:** 144–60, 203–176, 221–201, 283–224, 352–(13-0202), and 355 with the Pécs charter of 7 June 1382.
- **206** quotes a charter of King Béla IV dated 1366 in the text: 1266, his thirty-first year.
- **351:** the edition's summary calls the confirmed charter King Louis's; no. 278 is Queen Mary's.
- **235 and 225:** the note »Transumpt 11 May« names the day of the survey; the charter is of 22 May, its twelfth day.

## Vol. XVI, stage 3: readings (2026-12-25)
- **No Latin text printed:** 37 charters (list in `docs/volumes/cdc_vol16_1379-1385.md`) are summarised from the editor's summary alone.
- **Editor's summaries that the text contradicts or does not bear out:** 36, 96, 100 (Béla IV, not III), 127, 132, 139 (services, not tithe), 157, 196, 232, 234 (the transaction
  reversed), 239, 252 (Peter Gondola received the money), 262, 264 (a new gift), 265, 292, 299, 304, 340, 351, 359, 417 (a sale, not a lease). The points
  of 196, 232, 234 and 239 rest on the reader alone.
- **Senders not named:** 151, 160, 161, 163, 166, 167, 254, 263 are taken as Zadar, 224 as Queen Elizabeth (editor).
- **Sums that disagree within the text:** 1 (150 and 450 florins; 450 entered, doubtful), 204 (12,000 and 2,000 florins).
- **345:** »episcopum Albensem« may be a slip for Arbensem (Rab); our own suggestion.
- **Identifications resting on Engel**, doubtful except Streza (Pavlin Kloštar): Orboua, Kamarcha, Oryauicha, Palisna, Passtussa, Predysynch, Rachcha,
  Rakonok, Stupnicha, Zdench, Zenthlorinch, Budrouch, Medwe Blizna, Kekes; also Brezowicza (362, 414) as the market town at Kalnik.
- **Our own identifications, doubtful:** Tribohun = Tribunj, Grebac = Grebaštica, Suirnac = Zverinac, Telça = Telašćica, Bosilina = Marina, Bossiaua = Božava,
  Lubitoua = Ljubitovica, Prapratniça = Prapatnica, Zoncheto = Šumet, Boyna = Bojna, Varhel = Šenkovec.
- **Doubtful links:** 282–201 and 360–282 (the queen's earlier order is not dated in the text).
- **Sums not entered in `prices.csv`:** 31 (auction of 1378), 238 (recited sale), 272 (recited), 317, 322 (older acts), 323 (will), 331 (wine), 338 and 339
  (earlier purchases; 339 = 338), 382 (older pledge), 424 (redemption of the lands bought from Catherine).

### Blind second reading, Vol. XVI (2026-12-25)
52 charters of Vol. XVI (`second_reading.py prepare --volume 16 --also 196,232,234,239`: 50 drawn, the four from stage 3 included), read by a fresh
agent from the Latin and the source notes only (about 171k tokens). The 37 charters printed without text cannot be read twice and are not drawn.
Agreement between two machine readings, **not** accuracy. The counts are from before the corrections below.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 47 | 3 | 2 |
| issuer | 51 | 1 | 0 |
| action | 49 | 3 | 0 |
| form | 52 | 0 | 0 |
| text rests on | 50 | 2 | 0 |
| archive | 49 | 3 | 0 |
| prices | 5 charters | 2 | 0 |

Summaries, places of writing, places named and links were compared by eye; the Latin was read again for 31 of the 52 (232 and 317 only in part).

Settled against the text:
- **Date:** XVI/317 is 7 November 1383, not 31 October: the 26th day counts from the *eighth day of the octave* of Michaelmas (13 October), when the report on
  the oath was due, not from the octave. X/295 has the same kind of clause and the edition counts it so. Our own conclusion; no outside witness was looked for.
- **Summaries** corrected in both languages. Wrong: 56 (prizes may go to other Dalmatian towns; he is only to keep out of their sight on the way back), 158 (Dobra is
  the stepdaughter of Andrew de Cesamo, not his wife), 309 (the widow releases the executor *and* her son), 157 (a prebendary, not a canon), 293 (Blizna is a
  village of Medvedgrad castle). Unclear or incomplete: 9, 67, 269, 317, 416, 417. 330: Radem, not Raden (Croatian).
- 122, 128, 140, 165: »Sclavonia« of the Ancona council books was given as Slavonia; it now stands as written, with a doubt (probably the Dalmatian coast).
- **Act:** 318 to Order or mandate (the gift was made earlier; orders to pay count so elsewhere). **Price:** 196 is 53 marks, doubtful (the text has 50 once, 53 twice).
- **Source rules (`classify.py`, every volume; 13 values changed, each read):** the Ancona council books are a register: 15-0286, 16-0122, 16-0128, 16-0140, 16-0165
  (the four of XVI also get the archive Other); the Begna archive is no longer »Other«: 16-0253, 16-0341; »Pergamene, svežanj« of the Hvar chapter is an original:
  16-0384, 16-0419.
- **The four points of stage 3** (196, 232, 234, 239): the second reader, who did not see the editor's summary, reads all four as we do against it.

Kept as they were (judgement calls): 26 and 122 (no date in the text; ours follow the edition); 145 (the printed text has only »the said year«); 157 (St Helen of
22 May; no. 168 cites the charter so); the acts of 293 and 309; 416's issuer (courts of a count and his judges are »County or court official« in every volume;
XV/206 is the exception); 417's archive (the copy is in Zagreb, the original lost); 239 and 332 (copies whose original had an NRA number: where it is now is
not said, archive unknown); 317's sums (older sales, recited).
- »iobagiones castri« are called castle serfs in all volumes (330 and about 20 others); »castle warriors« would be nearer. Changed in all volumes on 25 December 2026 (user).

## Vol. XVII, stage 2: dates and apparatus (2026-12-25)
Doubtful dates, the edition's kept unless said (`date_checks.csv`): 31 (Dubrovnik, 29 December »1387«: 1386 or 1387); 180 (Queen Maria and Ban Emeric Bubek: 1382 or
1383, stored as 1382); 187 (indiction XII fits 1389); 194 (indiction XII in 1390); 353 (2 or 5 March 1393); 379 (indiction 1393, year 1394); 414 (no year in the text).
- **204** is moved from 1390 to 1392 on the indiction and the vacant post of count; **311** to 1392 because Dabiša was not king before March 1391; **438** to 1393 by
  the coronation of Boniface IX. All three are the project's own conclusions.
- **43, 45**: text against heading, no second witness. **98**: we count 22 February, the National Archives and the edition have 21. **285**: »Friday« does not fit.
- **275, 426**: St Dominic on 5 August. The National Archives date 426 to 6 August, which supports the reading of X/202 too.
- **6**: St Helen on 22 May (as XVI/157 and XVII/413); the National Archives agree.
- **127**: the original is one of five records of the same day (DL 50043–50047); the images were not compared.
- Links: 419 to XIII/202 or 203; the copied charters of 353 and 362 have two dates in the edition.

## Vol. XVII, stage 3: readings (2026-12-25)
- **Places of writing not identified or doubtful:** 37, 51, 91, 93, 147, 201, 215 (castle Rog), 217 (Velouici), 283, 289, 290, 302, 335, 343, 344, 345, 347, 378 (Zuchan),
  405, 442 (Ston, doubtful).
- **Royal charters whose place differs from the itinerary on the same day:** 71, 107, 208, 339, 385, 409. Probably issued by the chancery in Buda while the king was
  elsewhere (our own explanation); dates unchanged.
- **Identifications, doubtful:** Kneginec, Glavnica, Moravče, Čiče, Vugrovec, Rakitovec, Ljubač, Vojnovec Kalnički and Virje (the last two after Engel); Puncte dure = Vir follows the
  editor. Left open: Konska and Konschicha, Selyn (386), Zaua Zenth-Demeter (369), Velika (283), Gora (214).
- **Provosts:** 57 names Nicholas, provost of Požega, on 24 July 1387, earlier than the first in C. Tóth 2013, p. 57 (Rogerius, 1390). 82 names John, provost of »ecclesia
  Albensis«, on 30 November 1387: not among the Transylvanian provosts there (p. 37: Ladislaus to 1386, Nicholas Bebek from 1388); Székesfehérvár was not compared.
  105 and 111: Michael son of Dominic, »formerly provost of Zagreb«, is before the book's list (p. 74, from 1389). Our own observations.
- **Links:** 163 is given the act of 140 and 353 that of 198, the letters they seem to transcribe; the copied texts are not printed there.

### Blind second reading, Vol. XVII (2026-12-25)
50 charters of Vol. XVII (`second_reading.py prepare --volume 17`), read by a fresh agent from the Latin and the source notes only (about 157k tokens). Agreement between
two machine readings, **not** accuracy. The counts are from before the corrections below.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 49 | 0 | 1 |
| issuer | 50 | 0 | 0 |
| action | 45 | 5 | 0 |
| form | 49 | 1 | 0 |
| text rests on | 49 | 1 | 0 |
| archive | 48 | 2 | 0 |
| prices | 13 charters | 0 | 0 |

Summaries, places of writing, places named and links were compared by eye; the Latin was read again for 33 of the 50 (190 and 380 only in part), and for 253 and 364 outside the sample.

Settled against the text:
- **Summaries** corrected in both languages. Wrong: 254 (only one side was to bring more documents; the other declared it had none), 380 (the Tatar side did redeem its half),
  246 (Stephen is the grandson of Ban Mykch, not his son), 265 (the king's rebels did object), 22 (the witnesses swore before a notary, not before the counts; who did what to the ship),
  290 (*litterae fassionales* are a declaration, not a »confessional letter«), 97 (the galliot was to be armed by Šibenik, not fitted out for it).
  Unclear or incomplete: 62 (the envoy did not go), 102, 154, 250, 281, 379, 404 (galliot).
- **Beyond the sample:** 253 had the same fault as 246. 390 and 394 have the descent right; XIV/41 is about the ban's son himself. No other statution of XVII that we call unopposed has
  the clause of 265 (searched by its wording only).
- **Act:** 120 and 364 to Order or mandate, as the other instructions to envoys. XIV/225 stays a letter (»copia littere«).
- **Source rule (`classify.py`, every volume; 5 values changed, each read):** a charter printed from Smičiklas's modern copy in the Academy counts under the archive that held the original,
  whatever the order of the words: 16-0417, 17-0128, 17-0269, 17-0322, 17-0427 are now Posedarje (Begna family). This replaces the decision on XVI/417 above. 17-0151 (parish church
  of Rab) is Other, by hand.
- **Place:** »Scenis« in 178 is Siena (hospital of Santa Maria della Scala); our own identification.

Kept as they were (judgement calls): 224 (no date in the text; ours follows the edition); the acts of 290, 302 and 428 (the underlying acts are XIV/347, 279 and 386, whose texts the edition
leaves out here); 289 (making women heirs: a privilege); 132 as a new act (it confirms customs, not an earlier charter); 49 (archive unknown: a private owner named in Laszowski's edition);
97 (a 17th-century copy).

## Office-holders in Vols. VIII–XVI against the Subsidia series (2026-12-25)
`officeholders.py` finds 107 passages: Esztergom 18, Nitra 3, Kalocsa, Bač and Titel 28, Bratislava 2, Vác 0, palatines to 1342 56. About half name no person. The persons named
were compared with Subsidia 5, 9 and 11, except those listed as not looked up below.
- **Agree with the charter's date, cited on its page:** VIII/64, 139; IX/62, 66, 69, 70, 84, 89, 230; X/20, 28, 50, 111, 314; XI/425, 432; XII/273; XIV/143, 147, 171, 294.
- **IX/435** (1330): names Philip as palatine, who was dead by August 1327. Still doubtful; the list of dignitaries cannot be of 1330 (our own conclusion).
- **XIV/143** (27 June 1369) and **XII/273** (Albert, lector of Bač, August 1356) are later than the last dates the book gives for these men.
- **XI/434** (28 January 1350) names Nicholas on the very day the pope gave his provostship to Thomas of Telegd (p. 23): no conflict.
- **Not looked up:** X/425 (provost Nicholas, 14 February 1341: he would be the Nicholas of Vásár before the pages read); the custodes in XII/310 and 314; Dominic of St Thomas
  (XII/206); the canons in VIII/120 and XVI/206; Bač archdeacon Mike (VIII/216) and lector Thomas (IX/62).
- False finds or no office-holder of the books: XII/277 (a Pécs charter), IX/31 (Buda), XII/369 (no name), XII/443 (only the bishop of Nitra).

## Vol. XVIII, stage 1: text (2026-12-25)
- **Printed pp. 103–108 are missing from the scan** (HAZU DiZbi, record 197014): 73 breaks off, 74–76 have only their Summarium entry, shown as such. Flag `page_missing`.
- 29–32: the headings print 1935 for 1395; corrected in `document_overrides.csv`.
- 87, 276, 330: the text and the heading disagree on the date (`dates_read.csv`); 179: the edition doubts its day. For stage 2, with the 13 dates the program finds different.
- 334: the page of Codex Blagay is printed 107, probably 197 (our own guess, from 318 and 338).
- About 5,200 words with weak flags were not looked at.

## Vol. XVIII, stage 2: dates and apparatus (2026-12-25)
Doubtful, the edition's date kept (`date_checks.csv`): 87 (text 1395 and indiction 3, papal year 1396); 96 (indiction 5 fits 1397); 100 (7 or 21 September); 179; 184 (day missing in the text);
286 (undated, »c. 1398« does not fit the palatine); 330 (July in the heading, June in the text).
- **40 and 173** are moved to 24 August 1398 on the royal itinerary alone; **6, 105, 113, 288** on our own count, without a second witness.
- 40 and 173: the two archive records (DL 106213, DF 258501) agree in date and issuer only; the content was not compared.
- 194: the edition's 13 December 1376 is taken as a misprint for 1366 (XIII/423, whose own note names this copy). 232: the king's letter it names is probably 223.
- 171 »Maroth«: Aranyosmarót rather than Morović, our own guess from the itinerary.

## Leads from the Supplementa on the dates of Vols. I–VII (2026-12-25; NOT checked, NOT applied)
Supplementa I–II were searched by program for remarks on dates and on earlier volumes; pages without a text layer were not looked at. They have no list of corrections. They say nothing on
Vol. XVIII (Suppl. II ends in 1309). **Check each one against the text when that volume is in stage 2; do not take it over as it is** (user, 2026-12-25).

| CDC | Supplementa | What they say | Our first look |
|---|---|---|---|
| II/133 | I no. 8, PDF p. 73 | 15 Nov. 1175, by indiction 8 | **probably wrong**: in Zadar the indiction changed on 24 September, so 15 Nov. 1174 already has 8, as the CDC |
| II/301 | I, PDF p. 84 | printed again for errors of transcription | a better text, no other date |
| III/44, III/365 | I, PDF p. 87 | the agreement printed there is not simply that of May 1205 | only the beginning is the same; compare the texts |
| VI/339 | II no. 188, PDF p. 300 | 1282 | the CDC has 1281; not looked into |
| VI/502 | II no. 94, PDF pp. 181–182 | 29 Aug. 1287, not 3 Aug. | »die tertio exeunte Augusto«, indiction 15: the count supports it |
| VII/77 | II no. 151, PDF p. 259 | 27 June 1292, from Lucius | the CDC has 23 June from the Angevin registers: perhaps two orders |
| VII/103 | II no. 149, PDF p. 258 | Pentecost, 25 May 1292, full text | the CDC has only 1292 |
| VII/371 | II no. 204, PDF p. 313 | c. 1300, »clearer dating« | compare |

The same date or only a fuller text: I/41, V/921, VI/298, VI/367.
For the Supplementa's own stage 2: Suppl. I PDF p. 92 (1208: indiction 11 also fits 1283); dated only by indiction or by an archive finding aid: Suppl. I PDF pp. 80, 122, 136, 147, 179;
Suppl. II PDF pp. 147, 156, 266.

## Vol. XVIII, stage 3: readings (2026-12-25)
- **Places of writing not identified:** 26 (a Püspöki, 5 June 1395; which one), 66, 168 and 169 (Újvár, Vyhel), 177 (Keresztúr), 283 (Banya). No place is given in 44, 129, 130,
  132, 156, 215, 221, 226, 249, 250, 262, 265, 270, 292, 332, 339.
- **Identifications, doubtful:** Kerstyna = Krstinja by Vojnić (1, 6); Plaunicha = Gornje Plavnice, by Streza (52, 181, 189, 191; earlier volumes link this spelling to Glavnica);
  Camarcha = Novigrad Podravski (182, 183, 325; Engel has two); Rywcheuar and Kereztwr = Rovišće (171, 202, 209); Zelna = Sveti Ivan Zelina (213); Iazenye = Gornje Jesenje (299).
- **From the populus list, doubtful** (many are »somewhere near« there too): Hedrihouch, Miletinch, Clokochouch, Bakwa, Kozsolowch, Prezechna, Orehouch, Clenouch, Gregorianch,
  Zredissche, Gorbonokfew, Rogozna, Kopozouch, Lippa (205), Thomaseuch, Poclechane.
- **Orboch** (169, 224, 234, 249) is Vrbovec castle by Klenovec Humski (Orbolc in Engel), not the town Vrbovec; the editor's »Vrbovec« fits.
- **Left open on purpose:** Zerdahel, home of Martin Ders (several places of the name); Zenthberthalam (Engel's candidates are in other counties or uncertain); Topolouch and Thapolouch
  (244, 245, 247: Topolovac or Topolovec); Novigradum in 297 (between Senj and Bakar, perhaps Novi Vinodolski); »Almissia« in 296 (on Pašman, not Omiš); Budche (287) and Budcho (357), one merchant's
  home, not certainly Budva.
- **Links:** 193, 194, 196, 200, 299 and 348 are given the act of the charter they seem to transcribe; the copied texts are not printed there. 187 and 315 follow the editor's note.

### Blind second reading, Vol. XVIII (2026-12-25)
64 charters of Vol. XVIII (`second_reading.py prepare --volume 18 --also` with the 17 stage 3 left to be checked; 3 of them were drawn anyway), read by a fresh agent from the Latin and
the source notes only (about 181k tokens). The 59 charters without a printed text are not drawn. Agreement between two machine readings, **not** accuracy. The counts are from before the
corrections below.

| Field | Same | Differed | Second reader gave none |
|---|---|---|---|
| date | 56 | 3 | 5 |
| issuer | 57 | 7 | 0 |
| action | 53 | 11 | 0 |
| form | 64 | 0 | 0 |
| text rests on | 62 | 2 | 0 |
| archive | 62 | 2 | 0 |
| prices | 3 charters | 1 | 0 |

Summaries, places of writing, places named and links were compared by eye. The Latin was read again in full for 27 of the 64 and in part for 14 more; the other 23 only where the two readings
were set side by side.

Settled against the text:
- **Summaries** corrected in both languages. Wrong: 145 and 257 (the chapter's man is a prebendary, not a canon), 177 (Michael is the son of John, not of George), 184 (the letter goes to one commune,
  not to all the towns), 58 (»terra Silvana« is not Slavonia but probably Transylvania), 206 and 219 (the Monday after the *octave*), 346 (the estates pass to the archbishop *and* his brothers),
  174 (redemption only if the valuation is refused), 201 (two reports, the first without a writer's name), 280 (will of February 1396, not 1395). Unclear or incomplete: 3, 73, 195, 269, 307.
- **Beyond the sample:** the canon who is a prebendary also in XI/67, XI/409, XIII/257, XIV/39, XV/125, XVI/117 (every volume searched for the word); the dropped octave also in 252 (every volume
  searched by its wording only).
- **Act:** 178 to Order or mandate, as other instructions to envoys; 257 to Letter, report or note, as other reports of a summons; 300 and 337 to Boundaries or possession, as other introductions into
  an estate; 307 to Sale or purchase, as other auctions for debt.
- **Source:** the misprint »Orginal« was not read as »Original« (`classify.py`, every volume: 45 and 51 change); 150 rests on the same manuscript book as 128, 157, 161 and 170.
- **Place:** »Noginbaz« in 57 and 58 is probably Bács (Bač, Nagybács): the king was there on 5–14 November 1395 (Engel–C. Tóth 2005, p. 71). Our own conclusion, doubtful.
- **Links** added: 268 quotes 257, 294 quotes 292, 91 quotes letters of King Louis of 1358 and 1372; the will quoted in 280 is dated 3 February 1396 (indiction 4, Zadar year).
- **The points of stage 3:** the second reader, who did not see the editor's summaries, sides with us against the editor wherever our summary notes a disagreement. 3, 174, 195, 206 and 257 were
  corrected on other points.

Kept as they were (judgement calls):
- **Dates:** 214: »quinto die octauarum« is counted from the octave day (7 March), as 261 and 262 of the same bishop; the other reader has 28 February. 58, 73, 184, 197, 201, 276, 286: the text lacks the
  year or the day, ours follow the edition. 257: the text still calls Michaelmas »coming« on 30 September; 268 names the same term and supports the date.
- **Issuer:** 15 (a mutual promise), 58 and 201 (private writers), 83 (a count under Duke Hrvoje), 91 (a bishop and a ban together), 266 and 269 (a vice-ban counted as a court official in this volume, and since the user's decision of the same day as »Ban or magnate« in all;
  not so in XI and XII, and mixed in XVII: to settle once for all volumes).
- **Act:** 48; 280 (condemned to pay, as 216 and 282); 196, 214, 264, 299 and 348 (the underlying act is known from the charter they copy, whose text the edition leaves out here).
- **Archive** of 36 and 65: *Monumenta Vaticana* is a printed work, where the originals are is not said. **Sum** of 120: a contribution to redeeming a pledge, not a price.
- 286: »Zenthberthalam« stays doubtful as Bartolovec: 275 and 337 have another of the name in Virovitica county.

## Second reading of the riskier charters, Vols. XVI–XVIII (2026-12-25)
288 charters not read twice before: those with a doubt about the summary, disputes and settlements, and the longest tenth of each volume
(`second_reading.py prepare --risky`). Six fresh agents read only the Latin and the source notes (about 1.09M tokens). They are a chosen group, so the figures
below must not be added to those of the random samples. They show how far two machine readings agree, not how far either is right.

| Field | Same | Differ | Second reader gave none |
|---|---|---|---|
| Date | 260 | 10 | 18 |
| Issuer | 279 | 9 | 0 |
| Act | 239 | 49 | 0 |
| Form | 284 | 4 | 0 |
| Source | 277 | 11 | 0 |
| Archive | 281 | 6 | 1 |
| Sums (where either has one) | 22 | 10 | 0 |

Every pair of summaries was compared; the Latin was opened for about 50 charters where they disagreed on a fact. Differences of detail or emphasis were not followed up.
- **Summaries wrong, corrected (EN, HR):** XVI/132 (whose grandfather Marin was), 327 (the nun Marica is not the testator's daughter), 345 (provost of Valva, not Vác);
  XVII/29 (Molfetta, not Melfi), 108 (the abbot gives the oil, not the islanders); XVIII/61 (the village goes to Stephen first), 100 (three men did the three deeds).
  English only: XVII/226 (deputy of the vicar), 275 (»Stephen's kinsmen« was not in the text).
- **Unclear or incomplete, corrected (EN, HR):** XVI/29 (octave of Michaelmas), 83 (bishop »Croatensis«, before given as Krbava), 100 (privilege on liberties); XVII/90 (transfer of the
  archbishop), 364 (a Hungarian in Ban John's place); XVIII/127 (lands go to the royal castles; now with a doubt), 303 (Iugo).
- **Labels:** XVI/168 form; XVII/147 source and archive; XVIII/55 archive (Split); XVIII/26 and 55 source, by the rule in `classify.py`.
- **Molfetta (XVII/29):** the text has Melfitensis and Malfetensis. Simone Alopa was bishop of Molfetta 1386–1401 (`depalma2013molfetta`); that he is this Simon is the project's own conclusion.
- **Dates:** none changed. The ten that differ are cases already settled or flagged in stage 2 (XVI/338, XVII/353 and others) or years the text does not give. XVII/423 stays at 11 July:
  the king was at Đakovo 5–12 July 1394 (`engeltoth2005`), so St Margaret is 13 July.
- **Left as they are:** the other differing acts, mostly transcripts whose inserted act is not printed (the editor's summary names it, which the second reader could not see) and prohibitions or
  protests; sources »copy« against »original« for Smičiklas's transcripts of originals; vicecomites, governors and town judges as issuers; earlier prices, instalments and pledges only mentioned.

## Second reading of the riskier charters, Vols. VIII–XI (2026-12-26)
644 charters not read twice before, chosen as for XVI–XVIII (above): 361 of VIII–IX, 283 of X–XI. Ten fresh agents read only the Latin and the source notes (about 1.80M tokens);
three more compared the summaries of VIII, IX and XI and opened the Latin where they disagreed (about 0.63M); Vol. X was compared in the main session. Each fault had to be shown by the
Latin. A chosen group: do not add the figures to those of the random samples. They show how far two machine readings agree, before any correction, not how far either is right.

| Field | VIII–IX same / differ / none | X–XI same / differ / none |
|---|---|---|
| Date | 304 / 24 / 33 | 240 / 22 / 21 |
| Issuer | 337 / 24 / 0 | 262 / 21 / 0 |
| Act | 263 / 98 / 0 | 245 / 38 / 0 |
| Form | 345 / 16 / 0 | 268 / 15 / 0 |
| Source | 340 / 20 / 1 | 271 / 12 / 0 |
| Archive | 350 / 8 / 3 | 277 / 4 / 2 |
| Sums (where either has one) | 26 / 32 / 0 | 26 / 12 / 0 |

- **Summaries wrong, corrected (EN, HR):** IX/23 (matting for the grain, not ship's fittings), 189 (those put out came back in); X/134 (five war horses), 314 (provost of Titel, not Tihany),
  357 (the 1,000 hyperpers complete the 2,000), 382 (grandson, not nephew), 390 (arrears paid, not forgiven); XI/142 (Dobre sells, not the count and judges), 193 (abbot of St Mary in
  Zagreb, not of Topusko), 199 (Caravello, podestà, not Corner, count), 258 (year; who gets the rest), 309 (English only), 398 (octave of Pentecost), 437, 451, 453, 469.
- **»In iudicio remanere«** (XI/437, 451, 453, 469) is to be left liable to the court fine for default, not to lose the case. Searched in all volumes: no others. X/312 (»conuictum et remansisse«) stays.
- **Unclear, corrected:** VIII/324; IX/417; X/326, 353; XI/138, 236, 251, 318, 427, 441, 460.
- **Dates corrected** (reasons in `date_checks.csv`): VIII/309 (1313), IX/23 (1320), 207 (8 July), 266 (1328, probable), 408 (1300, from a register of Charles II), 415 (29 May), 472 (7 November),
  X/245 (2 May), 407 (1339), XI/220 (10 April), 370 (9 October). Doubtful: X/474 (year), XI/112 (day). Confirmed: XI/110, 346.
- **Places:** VIII/339 Želin, IX/37 Čiovo, 233 Parma, 295 Zagreb. VIII/104 is probably of Senj (the notary and the dating point there); the edition's guess, Krk, is kept.
- **Labels:** by rule in `classify.py`, »Lib. stat. capit.« is a manuscript book (14 charters), the Neapolitan »Arche«, the Florentine »Missive« and »originalni notarski prijepis« are read; the rest one by one.
- **Sums added:** VIII/466, IX/58, 377 (doubtful), 472. The others the second reader named are earlier deals, debts, fines or dowries.
- **Left as they are:** most differing acts (transcripts whose inserted act is not printed, mandates, protests), arbiters and town judges as issuers, date ranges stored by their first day (VIII/161, 172, 391).
  IX/23 »Francus notarius Guillelmi« is undecided.

## Second reading of the riskier charters, Vols. XII–XV (2026-12-26)
526 charters, chosen and read as above: 268 of XII–XIII, 258 of XIV–XV. Nine readers (about 1.59M tokens), four comparers, one a volume (about 0.99M). Agreement before any correction:

| Field | XII–XIII same / differ / none | XIV–XV same / differ / none |
|---|---|---|
| Date | 230 / 23 / 15 | 219 / 14 / 25 |
| Issuer | 249 / 19 / 0 | 238 / 20 / 0 |
| Act | 223 / 45 / 0 | 215 / 43 / 0 |
| Form | 257 / 11 / 0 | 250 / 8 / 0 |
| Source | 248 / 20 / 0 | 240 / 18 / 0 |
| Archive | 261 / 6 / 1 | 253 / 5 / 0 |
| Sums (where either has one) | 29 / 5 / 0 | 12 / 14 / 0 |

- **Summaries wrong, corrected (EN, HR):** XII/18, 60, 118, 144, 173, 263, 283, 309, 360, 385, 457; XIII/27 (English only), 30, 204, 233, 278, 285, 362, 396, 399, 416;
  XIV/11, 47, 77, 109, 112, 157, 310 (English only), 317, 356, 360; XV/16, 24, 77, 107, 116, 118, 168, 173, 186, 199, 209 (who gives the estate to whom was reversed), 220, 253, 263, 268, 297.
- **Unclear, corrected:** XII/46, 141, 205, 219, 288, 344, 414; XIII/8, 327, 334 (Croatian only); XIV/24, 70, 81, 84, 95, 108, 155, 208, 220, 409; XV/17, 43, 93, 134, 141.
- **Cyrillic:** the print is clear on the scan where the OCR is garbled. XIV/24, 70, 84, 95, 108, 155, 208 and XV/17, 77, 116, 168 now rest on the scan (two of them, XIV/24 and 208, looked at again in the
  main session). XII/46, 205, 219, 288 and 344 were made out from the OCR only and keep their doubt.
- **Dates corrected** (reasons in `date_checks.csv`): XII/84, 94, 146, 167, 210, 291, 308, 408; XIII/285 (1379, Urban VI, not 1364, Urban V; the project's conclusion); XIV/111 (20 January 1368). Days the
  splitter had lost: XII/223, 405; day of the inquiry: XV/309. Doubtful: XII/205, 412, XIV/271, XV/116.
- **Places:** XII/253 Split, 310 Villeneuve-lès-Avignon; XIV/66 Zalavár, 89 Daksa, 144 Óbuda. Sorgues has its own place now (X/205, XII/307, XIV/391, XV/42; before on Avignon).
- **Labels:** judges of the town court of Zadar are »Town or commune« (also XVI/385, 395, XVII/47); the rest one by one.
- **Searched in all volumes:** »(f)rater vterinus« is a full brother in these charters (XV/186, XVI/5 and XVIII/79 name the same father): eight more summaries said half-brother or uterine brother
  (XIII/115, XIV/87, 197, XV/88, XVI/3, 5, XVIII/44, 79). Dates »on the N-th day of the term«, not counted in VIII–XII before: 41 without a record were found by program and counted from the feast;
  one was wrong (XII/120, 13 May). For X/464, XII/206 and 248 the day of the term was not found. The program finds only clauses at the end of the text.
- **Sums added:** XII/426, XIII/396 (doubtful), XIV/23, 128. XV/141 is the same sale as XV/134 and is not counted twice. XIV/208 (700 perpers) was an earlier sale.
- **Undecided:** XIII/101 (whose mother Helen is), 136 (whether the 280 florins are the value of the lead); the issuer of XIV/5 and the place of XIV/84.
- **Over all 1,170 charters of VIII–XV:** 64 summaries wrong in fact, 17 of 644 in VIII–XI and 47 of 526 in XII–XV. Each volume had its own comparer, so the two shares are not strictly comparable.

## Vol. VII, stage 1: text (2026-12-26)
- 191: the broken word before »octubris« is read »mensi«; unsure.
- 267 ends »octauo,« and 252 »mediante . . . . .« in print: unfinished in the edition. 234 is printed in pieces with dots.
- About 3,200 weakly flagged words were not looked at. 375 and 376 (Cyrillic) are not usable as text.
- For stage 2, nothing changed yet: the 20 dates in `data/review/dates_vol07.csv`. Headings printed so, though the neighbours or the text have another year: 109 (1292, indiction 6), 177 (1293, text 1295),
  216 (1295, text 1296). 280 (text 1280, the edition's note: read »nonagesimo«), 359 (text 1305). 289: indiction 7. 336, 360, 361, 365 perhaps 1299 (the edition's own note on 360 and 361).
  315: Makušev has 1308. 36: the edition thinks of 1292. 52 and 53: before 11 August, by its note. 202 and 232: year read on the scan; 232 has 1296 in the text with indiction 10.
- VII/28 and VIII/109 share 65% of their wording: the same act? The summary of 247 is corrected in the Summarium. 301: »ep. 149« is printed, perhaps 249.
- Leads from the Supplementa for 77, 103 and 371 are in the table above.

### Vol. VII, charters from the Naples registers: other editions (2026-12-26)
Looked at: Makušev 1871 (Zapiski XIX, supplements 3 and 4), Rački (Arkiv VII, Rad XVIII), Wenzel (*Acta extera* I), *I registri della cancelleria angioina* XXXVI, XXXVIII–L (reach 1295), Minieri Riccio
(*Saggio* I–III and Supplemento I–II), the *Syllabus membranarum* (two volumes). Found by word search on OCR text, so a badly read page can have been missed.
- **Applied:** full texts for 67, 85, 126, 130, 271 and 347 (`editions.csv`); 126 redated to 8 July 1294.
- **No full text found for 30 notices:** 49, 75, 81, 82, 125, 131, 138, 141, 154, 155, 162, 172, 180, 197, 227, 233, 257, 287, 295, 314, 320, 321, 322, 327, 332, 344, 350, 351, 353, 354. Makušev and Rački give extracts too;
  the registers were destroyed in 1943. 315 is the notice of 317, 76 is complete as printed.
- **Dates doubted** (`date_checks.csv`), mostly because the indiction in Makušev does not fit the edition's year: 49, 82, 122, 131, 138, 172, 257, 271, 327, 353. For stage 2 to settle.
- **Printed twice:** 57 and 101, 82 and 122, 315 and 317; perhaps 46 and 138.
- **86:** *Registri* XXXIX no. 50 (from Perrat's microfilm) and Wenzel no. 117 have another version of the same day, a direct grant by Charles II. Our text (after Rački) confirms his son's grant. Not replaced.
- Also fuller or slightly different in Minieri Riccio, not compared word by word: 158, 159, 184, 342.
- **Checked afterwards (user's request):** Schipa (word search in the OCR text): notices and register folios, no new full text; he dates 82/122 to 23 June 1292. *Syllabus* II/2 (1845), the CDC's »T. III«: 332 and 344 are summaries
  of parchments issued at **Barletta**, not Naples (place of issue corrected). The list of 30 without full text stands.
- **Where a text could still be:** the State Archive of Naples, office for the reconstruction of the Angevin chancery: Perrat's films (made from 1932, given to the office) and its card file, which by the preface of *Registri* L (2010) holds transcripts for the years after 1294–95.
  L only begins the 8th indiction, so of the 28 notices taken from registers the 17 from December 1294 on (172 to 354 without 332 and 344) are outside the printed series. Budapest, Hungarian Academy: Óváry's copies, bundle 4 of the Historical Committee (309 pages for 1268–1300; Óváry 1890, p. 2).
  Neither was seen; whether they hold any of the 30, or where the Budapest bundle is today, is not known.
- **Three charters are a reign too late:** 107 and 108 are of January 1278, not 1293 (Wenzel took them from a register of Charles I); 187 is CDC VI/302 again, of 1280, not 1295. Shown by Ricci 2017, checked against Wenzel's source line and VI/302.
  Karbić (2000, 62 and 345) uses 107 and 108 as evidence for 1293. A program search for other VII charters taken by Wenzel from registers of Charles I found no more; OCR of his source lines is poor.
- **Outside the CDC, but already used in the literature:** wheat for the Templars of Vrana (»in Avarna«), September 1278 (*Registri* XLIV/2, p. 593 no. 198; Ricci 2017, 98–99); Charles Martel's embassy of April 1292 and the Zadar ships that carried it (Wenzel nos. 103–107; Ricci 111–112).
- **The two grants to the Šubići of 19 August 1292 (project conclusion):** both versions have been used, but none of the works read sets them side by side. The direct grant (Wenzel no. 117, *Registri* XXXIX no. 50) is what V. Klaić translates (*Bribirski knezovi* 1897, 57–58; again in *Povijest Hrvata* I);
  he cites no source there, but his wording and the spelling »Suczanmy« are Wenzel's. The confirmation (no. 86) is what N. Klaić 1974–75, 416–417 and 1994, 161, Karbić 2000 and 2004 and M. Granić (Radovi Zavoda HAZU u Zadru 36 (1994), 43) use.
  Antoljak 1972, 10 and 44–46, cites no. 86 and Klaić's translation together, as one grant. The CDC cites Wenzel 95–96 under no. 86 and the *Registri* cite no. 86 under no. 50, as if one text.
  N. Klaić 1976, 417 seen only in Google's snippets: it follows no. 86; its »new grant« is the second clause of the same text. Hóman 1938 not read (snippets of p. 89 do not reach the Šubići); Karbić 2000 was not reread for Wenzel's text.
- **144** (Andrew III gives the Šubići the maritime banate, 1293): authenticity disputed. The edition calls the text suspect; Antoljak 1972, 10–13 and 46, a forgery; N. Klaić 1974–75, 418–419, uses it as genuine. For stage 2.
- An order of 1277 for timber from Slavonia for the castles of Brindisi, Bari and Barletta (*Registri* L, additions, no. 781) was also not found in the works read (Karbić 2000 and 2004, Ricci 2017).
- **The grants to Vladislav of 19 August 1292 (85):** the *Registri* XXXIX have both a direct grant by Charles II (no. 52) and the confirmation of Charles Martel's grant (no. 54), each also under the queen's seal (53, 55); so had the Šubići (50, 51, and 86 with a queen's copy).
  The direct grant to Vladislav excepts the counts of Krk only as long as they stay loyal; the confirmation has no such condition. Wenzel's headings (nos. 115, 116) already tell the two apart. Krstić 2016 (p. 39), Fritz 2011
  use or mention the confirmation only or say nothing of two versions; Csukovits 2012 (pp. 54–55) treats Charles Martel's charters in general. Not read: Szűcs 1993 and Hardi 2007 (not found online). The comparison is the project's own.
- **Dinić 1955** (pp. 51–52, 57, 66; a scan on Scribd, not every page read) cites only CDC VII 103: a confirmation; no second version.
- **Kiesewetter 1999** (about p. 377; Google Books snippets only) knew the *Registri*, but cites all four entries for Vladislav (52–55) together as one enfeoffment, and for the Šubići equates *Registri* 50–51, Wenzel 117 and CDC VII/86, which are two different texts.
  He has Charles II himself grant the land around Drežnik and confirm his son's grant of the coast. Neither text says that: no. 50 grants both parts, VII/86 confirms both (project conclusion, from the two texts). His footnotes may say more than the snippets show.
- **Found online afterwards (2026-12-26, user's request):** Hóman 1938 (about p. 88, snippets) and 1936 (*Magyar történet* II, in full in the Hungarian Electronic Library): Charles Martel gave Slavonia to Vladislav and Queen Maria all Croatia to the Šubići; no grant by Charles II.
  Ćorović, *Historija Bosne* (1940; snippets) and *Istorija srpskog naroda* (Rastko): one grant, 19 August 1292. Kristó–Makk 1988 (snippets): nothing found on these grants. Fostikov–Isailović 2018, 17–18 n. 34: dated 18 August; a confirmation, the son's own charter undated;
  they question S. Ćirković's view that Vladislav first had the title from Andrew III. **Ćirković 1981, 450** (read on the user's scan): Andrew III gave Slavonia as a hereditary possession in 1292, Charles II »confirmed« it; no charter cited, his n. 3 names only Stanojević 1929 and 1934. Stanojević 1934 (110–112, Internet Archive) and its first version (*Narodna starina* 2/4, 1923, 69–70, Hrčak) have only the marriage contract of 24 August 1293 and nothing on Slavonia; the version of 1929 (*Raška* 1) is not read. His *Kralj Dragutin* (1936; read on Wikisource, which shows no notes) has Vladislav made duke of Slavonia in 1291 as a reward for loyalty to the **Angevins**: no document named, nothing on Andrew III. So no source for a grant by Andrew III has been found in the works read. Neither text of 19 August names Andrew III (project's reading). None names two versions.
- V. Klaić's date of 18 August for a grant by Charles Martel seems to rest on Wenzel's no. 115 (XVIII for XVIIII): project conclusion.
- **Comparison with other recipients (2026-12-26, user's request):** *Registri* XXX, XXXII, XXXIII, XXXV, XXXVI, XXXVIII–L searched by words for 1289–1295, not read through. The full set (direct grant and confirmation, each also under the queen's seal) was found only for Vladislav and the Šubići.
  For John Kőszegi the mother granted while queen and the son confirmed afterwards (67; licence for war 58, repeated by Charles Martel in April 1292). In 59 (6 January 1292) Maria transfers Hungary with »omneque dominium directum et utile« and reserves nothing, yet both parents grant and confirm there on 19 August.
  Nearest parallel: 184 (1295), where Charles II consents, ratifies and himself grants Paul the banate »quantum in nobis est«. Project's own conclusions.
- **86 and the direct grant** (*Registri* XXXIX no. 50) use »confirm« only for Dyesnich, Suczanny and Pset, not for Croatia and Dalmatia (project's reading). If Dyesnich is Drežnik, Andrew III had given it to Stephen Babonić on 27 February 1292 (64).
- **130 and 167 are one letter, of 1 September 1293**, not 1294 (7th indiction, second year of Charles Martel). Kekez 2011, 74 n. 318, following Ančić, decides for 1294. 167 redated.
- **Fritz 2011, Ančić 1997 and Nicolini 1935, 1955 read afterwards** (2026-12-26; Ančić only pp. 80–89 closely, the rest by poor OCR). Fritz (26, 31, 33) and Ančić (81, 86–89) know only the confirmations. Ančić 86–87 already sets the two gifts of Drežnik in 1292 (64 and 86) side by side.
  For 130/167 the literature has 1293 (N. Klaić, as Ančić reports), 1294 (Ančić 84 n. 8, Kekez) and 1295 (Fritz 27); the indiction gives 1293. »Ladislai bani« in the *Registri* agrees with 311, which also calls the late Radoslav »Ladislaus«.
- **271 and 306 are probably one charter:** Makušev's extract and Wenzel's full text (which we also gave to 271). 11th indiction = 1298, the year in 306 is 1299. Linked as doubtful; for stage 2.
- The robbery of 1292 at Spinarizza is printed in Nicolini 1955, 96–97 (24 May, 5th indiction), the embassies between Venice and Charles Martel in Nicolini 1935, 270. Nicolini's *Codice diplomatico* (1267–1278) was not found online.
- ***I fascicoli della cancelleria angioina* I–III** (Accademia Pontaniana, free) searched by words: nothing for the CDC. Palmieri's inventory (2018), p. 96, describes the account of Queen Maria's treasurer for June–August 1292 (bundle 62); no text found.
  Useful later for Vol. VI and VII only as background: the grain official Henry de Herville of 297 and 307 has an account of 1298–1300 there (bundle 69).
- **Not in the CDC and not found in the local literature** (word search only): Marino Rosabet of Trogir, 1292 (*Registri* XXXVI, no. 276); men of Dubrovnik robbed in the bay of Spinarizza by Vincencius Cornu of Trani, 1292 (XXXVI no. 264, after Nicolini); embassy to Venice over Hungary, 1292 (XLII no. 12).
- **Place of issue of 85 and 86:** »Brinonie« is Brignoles in Provence (*Registri* XXXIX, index; Charles II was in Provence), not Brignano near Salerno (`issue_place_ids.csv`, unreviewed).
- **233, for stage 2:** »in maritima Tortoni de pertinenciis Alexine« (near Lesina) is where the grain was loaded, not the place of issue; the CDC's »U Tortoni« looks wrong.
- **Database *Mezzogiorno medievale*** (Univ. of Naples, 2026) searched for 1291–1301 by 28 names and by the day of 31 dates: no full text of any of the 30. Notices only: 82 (*Registri* XXXVI p. 71 no. 294), 141 (XLVII p. 22 no. 87) and 46 (XLIV, from the CDC itself; perhaps the same act as 138).
  Names are spelled in many ways, so a miss is possible. The *Registri* are not known to have used Makušev for these acts; they cite Makušev at least once (XLIV/2, add. no. 634).
- The Accademia Pontaniana's database ricostruzioneangioina.thearchivescloud.org returned nothing for any search on 26 Dec 2026. The printed *Registri* on the Academy's page end with vol. L.
- Not looked at: Acta Albaniae; Nicolini's *Codice diplomatico*; Monti 1936; de Regibus 1934; Hóman 1938.

## Printed gaps and footnote marks in Vols. VIII–XVIII (2026-12-26; NOT looked at on the scan, NOT applied)
`print_checks.py`, made for Vol. VII, was run on the published volumes. The program's lists, not checked one by one:
- **1,526 places where the edition prints a row of dots and our text shows no gap** (VIII 157, IX 106, X 249, XI 193, XII 151, XIII 199, XIV 140, XV 44, XVI 73, XVII 159, XVIII 55). In VII, 12 of 158 such
  hits were left after the work and are specks or OCR spellings, so most of these should be real.
- 669 charters where footnote marks and footnotes do not agree in number (VIII 110, IX 59, X 95, XI 86, XII 94, XIII 85, XIV 59, XV 48, XVI 18, XVII 10, XVIII 5). Many will be harmless (`*`, lost marks);
  in VII, 12 charters had lost a note to their neighbour.

## Vol. VII, stage 2: dates and apparatus (2026-12-26)
Reasons for each date in `date_checks.csv`; result and counts in `docs/volumes/cdc_vol07_1290-1300.md`. The leads from the Supplementa were checked: 103 taken over, 77 and 371 noted as doubts.
- [ ] VII/10: year 1290 in the text, 1299 in the National Archives (DL 34092): read on the picture.
- [ ] VII/11: no year in the text; the National Archives have 9 June 1295. Their reason is not known.
- [ ] VII/55: DL 32892 is another charter in the archive; find the right number.
- [ ] VII/78 and 119: 26 June or 29 May 1292 for the grant; it decides whether 119 is of 1292 or 1293.
- [ ] VII/309–311: 1298 after the indiction (project conclusion); Kekez 2011 has 26 November 1299 for 311.
- [ ] VII/360 and 361: only »before 30 April 1300« is certain; 1299 is the edition's.
- [ ] VII/371: ban of Severin, 1275–1280 (National Archives), or Paul Šubić, 1300 (edition): not dated anew.
- [ ] Double printings with two dates, left so because one of the dates is open: 46/138, 48/139, 271/306.
- Links left out: 9/341 as a transcript of 12 and XIV/307 as the source of 213 (another letter of the same day).
- VIII/295 cites the bull VII/261 as of 1299; the regnal year gives 1298 (noted on the link).
- Prices left out: 166 (no sum), 208 and 312 (money alongside an exchange), 177, 258 and 289 (earlier deals), 336 (valuation), 270 and 290 (debts), 367 (ransom of a slave), 87 (rent), 247 and 356 (leave for the sales in 220 and 357).

## Vol. VII, stage 3: readings (2026-12-26)
- [ ] **First names in the English summaries:** the readers' instructions ask for Croatian forms (Ivan, Pavao); Vols. X–XVIII mostly have English ones (John, Paul), VIII–IX mostly Croatian. VII follows X–XVIII. The user should decide which holds.
- [ ] VII/11 orders that Oguz be put in possession of Lusuna and Orihoch; VII/92 (26 November 1292) grants Ogyoz the same villages. So 11 is probably later than 92, which agrees with the archive's 9 June 1295 (project conclusion). Date not changed.
- [ ] VII/36 names both Egidius and »Madius« as captain; that its sentence is VII/35 rests on the same parties and objects.
- [ ] VII/250: »Paulus filius eiusdem« is the son of Thomas or of Peter.
- [ ] VII/326, 331, 336: the convent »Waradiensis« is Pécsvárad (National Archives) or Oradea; left without a place.
- [ ] Florence is in the gazetteer twice (pl-0065, pl-1285), an older fault: merge.
- The editor's »hrvatski ban« for a ban of Slavonia, and »Hrvatska« for *Sclavonia*, are his usual wording; noted as a doubt only for bans and dukes.

## *Mezzogiorno medievale* against the CDC (2026-12-27; leads, nothing entered in the database)
https://mezzogiornomedievale.unina.it (ed. R. Delle Donne, FedOAPress 2026; texts CC BY-NC-SA). Searched by about 40 name forms: 1,874 documents matched, reduced by keywords to about 550 passages.
Compared by word search with the text layers of CDC II–VII and Supplementa I–II. »Not found« means not found that way: OCR errors can hide a match, and other literature was not checked.
Not looked at: most hits for Ragusa and Cattaro, the 14th century beyond a few dates. RCA = *I registri della Cancelleria angioina*.

**Not found in CDC II–VII or Supplementa I–II**
- 1172, Alexander III to the archbishop of Bari: the dispute with Dubrovnik over the see of Kotor (*Cod. dipl. barese* I no. 52). March 1223, Frederick II: citizens of Kotor free of anchorage and tolls in Bari, repeating a grant of 1195 (Huillard-Bréholles II/1, 342).
- 1240, Frederick II to the admiral Nicolino Spinola, two letters: outlaw »tota Sclavonia« for piracy; Dubrovnik, Split, »Dalmatia« and Zadar first to give surety (ib. V/2, 687 and 782; the second 29 February).
- 9 August 1240, Gregory IX calls the bishop of Zagreb and Duke Coloman to the council (MGH Epp. saec. XIII, I no. 781). 12 December 1240: the letter on Marcellinus of Arezzo that CDC IV/194 (1244) refers to (no. 795).
- 17 April 1247, Innocent IV to the archbishops of Split, Zadar and Dubrovnik: receive the legate Octavian (ib. II no. 323). 18 July 1254: Philip of Zagreb and friar Ecce as envoys of Béla IV about Bohemia (ib. III no. 297; CDC IV/492 is another letter of that day).
- September 1257 and July 1259, Manfred's treaties with Venice: men of Zadar (1259 also Dubrovnik) treated like Venetians in the kingdom (MGH D Manf. 79; Capasso no. 266).
- 22 October 1269, Michael Zadulin of Zadar: lent money for the voyage of the abbot of Monte Cassino to Hungary, and sent as an inquirer through the Regno (RCA VII p. 271 no. 14; V p. 112 no. 60, printed »Iandulinus«).
- 2 February 1270, Lampredius de Nicola, Nicolaus de Burzito and Grisogonus de Rainerio of Zadar: their ship *Sanctus Crisoganus*, chartered for Acre, held at Trani (RCA III p. 248 no. 761).
- 16 June 1270, Charles I asks the count and commune of Zadar for three armed galleys (RCA V p. 83 no. 353).
- 18 April 1273, Petrus de Vico of Zadar sold another man's grain at Syracuse on the way to Tunis and fled (RCA X p. 47 no. 172).
- 30 March 1275, fleet against the Dalmatian pirates to gather at Vieste; 10 April 1275, John, provost of »Glogona«, sent to Hungary and Slavonia (RCA XV p. 102 nos. 139–140; summaries only).
- 21 April [1277, 5th indiction], safe conduct for two years for Domaldus and Jacobus Cedulini of Zadar (RCA XVI p. 46 no. 152). The king owed Domaldus 204½ ounces (XII p. 257 no. 345; cf. Nicolini 1935).
- 1 May 1277, 200 salme of grain for the bishop of Trogir (RCA XV p. 13 no. 51). 13 September 1277, ship with 1,400 salme for Trogir, and 200 Saracen archers of Lucera made ready (XVIII p. 253 no. 534).
- 1277–1280, timber »de Sclavonia« for the castles of Apulia, paid with salt (RCA XVI p. 76 no. 291; Sthamer I no. 504 and II/1 nos. 573, 591–592).
- 28 January 1278, letter to Ban Paul, count of Bribir and Split, on Hungarian affairs (RCA XIX p. 154 no. 215). It belongs with VII/107–108.
- 3 September 1278, grain for the Templars of Vrana, preceptor Francus (RCA XLIV/2 p. 593 no. 198; used by Ricci 2017). 1280, ships of Matheus Mergelis, George, »Lisionus« and Tonni of Zadar (ib. pp. 623–630).
- Before summer 1292, passage of Charles Martel's envoys to »Sclavonia«, the bishop of Ravello and the Templar Hugo de Monterotundo among them, on the ship of »Andreas banus« of Zadar (RCA XLV p. 82 no. 33; »banus« may be a misreading). Day not given. The embassy is in Vol. VII and Karbić 2000; only the payment for the ships was not found.
- After 1300, leads only: 15 June 1307, pirates from Dalmatia »cui preest Paulus banus Croatorum« (Caggese I p. 81). No document of that day in Vol. VIII. (The 200 florins of 1335 to »Elena banissa«, listed here at first, are X/151.)

**In the CDC already, so not new:** the treaties of 1274 against Omiš (VI, PDF pp. 82–84, 96–97; Suppl. II, PDF p. 80); pirates of 1271 (V, additions, 35); Desa of Trogir and Mattafarro 1280, hostages at Trani 1279, Pontius de Fay 1276 (VI);
grain and safe conduct for Paul's men (VII/107–108); Manfred for Split 1259 (V); Trisulti 1234 (III).
- [ ] CDC IV/125, Frederick II for Trogir: 29 December **1225** in MGH D F II no. 1151 (so already Ficker, whom the CDC cites), not 1241. For stage 2 of Vol. IV.
- [ ] The site dates Frederick's letter on piracy 14 March 1251, after his death: it is CDC IV/195, 1244, to the men of Omiš (»Dalmasii«), not of Dalmatia.
