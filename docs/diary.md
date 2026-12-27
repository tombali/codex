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

## 2026-12-07 - First push, tabs on the charter page

**Done**
- Committed and pushed the website to branch `vol08-website` (the GitHub repository is public).
- Charter page now has tabs; the boundary walk tab shows the boundary Latin under the diagram.

**Decided**
- The side column is gone: map and places are in Places, the facts and editions in Details.

**Open**
- The tab change is not committed. No pull request or merge into `main` yet.

## 2026-12-07 - Literature for the boundary walks, no. 267 on the map

**Done**
- Saved ten articles and Bartal's glossary to `sources/secondary/boundaries/` (local only).
- Checked walk words in Kostrenčić's Lexicon and Pisk; corrected no. 135 and no. 10.
- No. 267: Čanjevo, Paka and a possible Lupoglau shown on today's streams and roads.

**Decided**
- Everything taken from literature is cited on the page; our own inferences are labelled as ours.
- No boundary line is drawn on the real map, only marks that can be placed.

**Open**
- Vopoglav = Lupoglau needs a check by someone who knows the ground.
- Committed and pushed to `new-views`.
- Later: the user supplied Dobronić 1952; filed with the literature. Nothing in it changes the six walks.

## 2026-12-07 - Boundary walks stay schematic

**Decided**
- No modern maps for boundary walks. All border data is saved for later processing.

**Done**
- Removed the no. 267 map, its fetch script and map files; kept the located points and literature.

## 2026-12-07 - Charter text checked against the page images

**Done**
- Cut doubtful words out of the scan (`pipeline/scan_check.py`) and read them: charter texts,
  Croatian summaries, date lines and source notes. About 5,000 words checked, about 3,000 corrected.
- Corrected summaries changed some names (e.g. nos. 103, 135, 221, 255, 257); the English summaries
  were revised to match, and quotations for places and boundary walks updated.
- `ocr_check.py`: 6.0% of 182,482 words disputed between the two raw readings (a measure of the
  scan, unchanged by corrections). `validate.py`: all quotations and English summaries match.

**Decided**
- The edition's own spelling stays (ç, "(!)", printed oddities). Footnote marks are kept as superscripts.

**Open**
- The readings are the assistant's, from images; nobody has proofread them.
- Not checked: high-level flags on common words, low-level flags, the nine Cyrillic charters.
- A few words could not be read or located and stay flagged.
- Committed and pushed to `new-views`.

## 2026-12-07 - Common words checked, six dates fixed

**Done**
- Read the remaining strong flags on common words outside the Cyrillic charters: 1,862 words,
  533 changed, 9 unreadable. Typical: decern/decem, Nicoiao/Nicolao, hie/hic, and italic digits
  in source notes (archive and page numbers).
- Fixed the dates of nos. 73, 142, 179, 197, 242 and 268, found by comparing each date line with
  the stored year, month and day; all six lines were checked on the scan.
- `ocr_check.py`: 6.0% of 182,482 words disputed (raw readings, unchanged). `validate.py`: all
  quotations and English summaries match. Website rebuilt.

**Decided**
- A date range is stored by its starting date.

**Open**
- Strong flags left: 1,665 = 1,577 in the nine Cyrillic charters and 105 others, mostly problems
  of the whole document (no source note found, year differs from the Summarium, no. 152 missing).
- Low-level flags (about 4,500) not checked. Readings not proofread by a person.
- Committed and pushed to `new-views`.

## 2026-12-07 - Whole-document problems, dates, Hungaricana

**Done**
- Fixed the problems of whole documents: no. 152 recovered, text of nos. 80 and 470 restored from the
  scan, source notes and footnotes moved to their fields, cut notices rejoined.
- Checked dates against the Latin dating clauses: 203 agree in year and day, 147 in year or day only,
  115 could not be read by rule. All 10 differences were looked at. Six edition dates corrected:
  121 (22 April), 155 and 163 (1309), 374 (1318), 411 (1319), 418 (1317).
- Hungaricana: records looked up by DL number; 51 charters linked (37 the charter itself, 17 a later
  document carrying the text, 10 probable; some have more than one kind).
- Where Hungaricana's catalogue date differs (nos. 33, 232, 357, 375), the dating clause supports
  the edition.

**Decided**
- The edition's date line stays as printed; the corrected date is used for sorting, maps and charts.
- Cyrillic charters are left for later; they stay flagged (nos. 18, 22, 66, 78, 79, 90, 284, 439, 469).
- Hungaricana refused a scripted lookup (403). The script was removed; no workaround.

**Open**
- Dates marked doubtful: nos. 18, 193, 211, 426, 446. The 115 unread dates are unchecked.
- Hungaricana search for charters without a DL number is not done (needs lookups by hand).
- No text has yet been compared with the charter images themselves.
- Footnotes inside texts were found by phrase search; others may remain.
- Corrections and readings not reviewed by a person.

## 2026-12-07 - Volume IX (1321-1332), year styles

**Done**
- Vol. IX split into 474 charters, none missing (four numbers the OCR lost were recovered).
- OCR check: 182,740 words compared, 7,978 disputed (4.4%; Vol. VIII had 6.0%). Date lines 2.7%,
  text 3.0%, summaries 19.8%, source notes 16.4%. No Cyrillic or Greek. 1,456 rule corrections.
- Croatian summaries and date lines: doubtful words read on the scan (243 summary words and 16 date
  words changed; 14 summary words still doubtful).
- Source notes, footnotes and sheet marks left inside texts moved out. Page 350 of the scan is cut
  off at the left (nos. 280, 281): flagged, summary of 281 supplied in brackets.
- English machine summaries for all 474, unreviewed (`summaries_en_vol09.csv`).
- Dates: 15 corrected, 10 doubtful. Vol. VIII: one more corrected (no. 361) and five more doubtful.
- Date check extended: papal regnal years without "pontificatus", indictions.
- Year styles added to CLAUDE.md from the user's links and Stipišić (1991), 185-198. The edition's
  Zadar winter documents are consistently converted from the 25 March year.
- Hungaricana: 61 Vol. IX charters linked (49 the charter itself, 8 probable, 4 a related document).
  DL number of no. 31 was misread (2001 for 2061).
- 18 new places of issue (positions unreviewed). Site rebuilt: 949 charters, 1300-1332.

**Decided**
- A date that depends on an unknown year style is marked doubtful, not changed. No. IX/133 was
  changed (30 December 1322) because both the style given by Stipišić and the indiction agree.
- Dates that fall outside a volume's years after correction (IX/454, 1332) are kept.

**Open**
- Doubtful words in the Latin texts and source notes of Vol. IX are not yet read on the scan
  (about 2,300 and 1,500 candidates). They are flagged and highlighted.
- DL numbers of IX/28 and IX/99 are as printed but the archive's records under them do not fit.
- Hungaricana search for charters without a DL number is not done.
- Find A. Matijević, "O nekim poveljama pogrešno datiranim u Smičiklasovu zborniku", Vjesnik Kr.
  državnog arhiva 7 (1937), 11-26.
- No place mentions or boundary walks yet for Vol. IX.

## 2026-12-07 - Matijević's article; VIII/426

**Done**
- Read Matijević (1937): redates IV/198 and IV/259 and doubts V/640. Nothing on Vols. VIII or IX.
- Applied the method (pope against place of issue) to the papal letters of VIII and IX that give a
  place: VIII/426 fails. Redated to 29 March 1413, as Popić and Bećir (2023), 82, already do.

**Decided**
- The editor's summary ("John XXII") stays as printed; the date note says the pope is John XXIII.

**Open**
- Pages 21-26 of Matijević are missing from the copy.
- The English summary of VIII/426 follows the editor ("John XXII"); recorded in its date note.

## 2026-12-07 - README

**Done**
- Pull request #2 (Vol. IX) merged. README written; the build without scans was checked to need
  only the Python standard library.

**Decided**
- Nothing new.

**Open**
- README not committed yet.

## 2026-12-08 - Vol. IX checked against the scan (branch vol09-scan-check)

**Done**
- Read about 4,260 doubtful words (Latin texts, source notes, last date lines and summaries) on the
  page images; about 2,590 corrected.
- Moved the editorial notes still inside charter texts out of them.
- Rebuilt, checked dates and validated: all quotations and English summaries match. `ocr_check.py`:
  4.4% of words disputed (text 3.0%, source notes 16.5%, summaries 19.9%, date lines 2.7%).
- IX/418 date confirmed (the program does not read the spelling "tricesismo").

**Corrects the Vol. IX entries above**
- There is Cyrillic in Vol. IX: six charters, read by the OCR layer as Latin letters and so not
  detected. Two more have a Glagolitic note on the back.
- Not all notes had been moved out of the texts; about 50 charters still had some.

**Decided**
- A charter with any Cyrillic or Glagolitic is marked unreliable as a whole.

**Open**
- About 50 strong word flags in other Latin texts and 1 in a source note: not located or not
  readable (page 350 is cut off).
- The Latin parts of IX/217, 236, 249 and 363 are not checked, nor are the low-level flags.
- The readings are the assistant's, not proofread by a person.
- Committed with the README on branch vol09-scan-check; not merged into main.

## 2026-12-08 - Publishing and hosting

**Done**
- Pull request #3 merged.

**Decided**
- The site is not published yet.
- There must be an option to use an actual server and database.

**Open**
- What the server is for (search, corrections by users, size) and where it would run.

## 2026-12-08 - Recheck of Vol. VIII and the unread dates (branch vol08-recheck)

**Done**
- Vol. VIII: footnotes moved out of about 25 texts. The same search found eight Vol. IX texts still
  holding notes, although I had reported them moved out, and Cyrillic in IX/248.
- 175 dates read by hand. One wrong date found: IX/97 is dated 20 June 1323, not 20 February.
  IX/217 doubtful (31 or 28 October). Five date ranges moved to their first day.
- Build and validate clean. OCR check: Vol. VIII 6.0% of words disputed, Vol. IX 4.4%.
- Lessons written into CLAUDE.md.

**Decided**
- A date with nothing in the text to check it against is listed as unchecked, not confirmed.

**Open**
- 71 dates rest on the edition alone, 9 are in Cyrillic (docs/review.md).
- No new hidden Cyrillic or Glagolitic found in Vol. VIII by searching; pages were not all looked at.
- IX/97 not checked against an outside source.

## 2026-12-08 - Places and walks for Vol. IX; Engel exports (branch vol09-places)

**Done**
- 296 place mentions in 204 charters, 149 of them placed, 18 doubtful; 45 new places.
- Boundary walks for nos. 4, 256, 294, 316 and 457 (65 steps); three looked at in the browser.
- One more source note found inside a text (IX/294) and moved: the recheck had missed it.
- Engel exports from the user stored in `sources/secondary/engel/`. Identical copies not kept; the old
  `engel.csv`, which had lost accented letters, deleted. Same 4,431 Slavonian settlements load.

**Decided**
- A name is left unlocated rather than guessed.

**Open**
- All positions and walk readings are unreviewed.
- The estate table (owners in 1382, 1439, 1498) is stored but not loaded. No Engel file has coordinates.
- Not yet merged into main.

## 2026-12-08 - Links between charters and sale prices (branch charter-links)

**Done**
- 171 links (93 between printed charters, 9 doubtful); six texts printed twice.
- 141 sums from the Latin texts, each with the words that state it; two read on the page image.
- Charter pages show related charters and price; two price charts (small pounds, marks).
- The links exposed wrong stored days: 14 corrected.

**Decided**
- Currencies are never converted. Rents, exchanges and illegible sums are not counted as prices.
- Both jobs are now rules for every volume (CLAUDE.md).

**Open**
- All links and sums are unreviewed. Links come from the editor's remarks, summaries and footnotes;
  charter texts were not read through for further citations.
- The rule-based "action" category is rough: many charters classed as sale or pledge are neither.

## 2026-12-08 - Action category (branch charter-links)

**Done**
- Found why papal letters showed as sales: the rule matched "kupu" inside "biskupu". Rules anchored.
- Read the summaries of all 949 charters and recorded one main act for each.
- Added categories: exchange or division, boundaries or possession, appointment or election,
  privilege or permission, agreement or oath, letter or report, debt or payment, council decision.
  "Dowry or will" became "Family, dowry or will".
- Compared with the prices: all priced charters are sales or pledges except VIII/231, IX/216, 237
  (confirmation, promises to pay) and IX/375 (pledge that became a sale).

**Decided**
- A confirmation or transcript of an older act counts as confirmation, whatever the older act was.
- A machine reading is stored as `machine` and unreviewed, never as a person's decision.

**Open**
- Readings rest on the editor's summary only (long ones cut at about 160-230 characters); the Latin
  texts were not read for this. Borderline cases are not flagged one by one.
- The issuer category is still by rule and was not checked.

## 2026-12-08 - Issuer category (branch charter-links)

**Done**
- Drafted each issuer from the editor's summary and the Latin opening, then read the cases where
  they split, were missing or looked wrong. 333 charters have both witnesses agreeing.

**Decided**
- An act made before a chapter, convent or official counts as issued by them.
- The doge of Venice, town courts and court heralds count as town or commune; papal collectors as
  papal; arbitrators and notarial acts of individuals as private persons.

**Open**
- 178 "private persons" are mostly charters where neither witness names an authority; their
  summaries were looked at, not each Latin text. All unreviewed.

## 2026-12-08 - The six conflicting dates (branch cited-dates)

**Done**
- Checked each on the page image; one on the manuscript at Hungaricana (DL 33721).
- Four settled, two left open (docs/review.md). No printed charter's own date was changed.
- IX/66: marked doubtful. Margetić (1997) holds that the privilege in this form was drawn up shortly
  before 1358; the support from nos. 67-69 for 8 October is the project's own observation.
- Found VIII/285 and IX/164 had lost part of their text to the footnotes; restored from the page.
  VIII/285's price was missing for that reason.

**Open**
- VIII/396 and the 1270 date, above. CDC vol. V is not among the sources.
- The 1268 manuscript reading is the project's own; the archive catalogue gives the same day.
- Margetić was read only in the passages on these dates and conclusions.

## 2026-12-08 - Four new views (branch new-views)

**Done**
- Connections map layer (150 charters, 118 connections), "how far back" chart (134 links), three
  grids of issuer, action and year, and chain diagrams on 99 charter pages.
- Counts on the pages compared with the database. Checked in English and Croatian, light and dark,
  and in a 400 px frame; no console errors.

**Decided**
- The editor's cross-references ("cites") are not counted as reuse of an older charter.
- Charters outside these volumes are not joined across citations: two mentions of one date and issuer
  may or may not be the same charter.

**Open**
- All four rest on unreviewed data: places named in summaries only, machine issuer and action, and
  links known only from the editor's remarks.
- 580 charters name no identified place, so the connections map shows a small part of the whole.

## 2026-12-08 - Data quality, stage 1, and a translation check

**Done**
- Better source-note rules in `classify.py`; 13 leftovers and the form of 159 charters read by hand.
- Six double printings (not three, as first said) counted once in maps and charts.
- Searched online and in N. Klaić (1972) for translations (details in docs/review.md). IX/256 was
  found misdated through Halász–Miljan (2014) and corrected.

**Decided**
- "Confirmation or transcript" remains as an action only where the summary does not say what was
  confirmed or copied.

**Open**
- Stages 2-4: accuracy sample for the user, places, people pilot.
- The rule-based archive and source values have not been checked one by one.
- The accuracy sample should compare summaries with the Latin, not only English with Croatian.

## 2026-12-08 - Newer editions

**Done**
- The user's rule: a newer edition replaces the Codex diplomaticus text, and all editions used are
  listed. Applied to the three charters found (IX/421, VIII/448, VIII/324); rule added to CLAUDE.md.

**Decided**
- The CDC text is kept in the database (`original_cdc`), not shown. Numbering, date line, Croatian
  summary and source note remain the CDC's. Two English summaries were corrected from the newer text.

**Open**
- IX/421: 1330 or 1321. Rights to reproduce the newer texts, before publishing or pushing.
- Barada's and Popić–Bećir's Trogir editions are not held; image-only books were not searched.

## 2026-12-08 - Places, accuracy sample, people pilot

**Done**
- Places of writing unmapped: 52 to 21. Named places unidentified: 262 to 223.
- Accuracy sample written (441 claims) for the user to judge.
- People pilot on the same 50 charters (332 mentions).

**Decided**
- Field names and bare name matches are left unidentified rather than guessed.
- A name alone never joins two people.

**Open**
- The user's verdicts in `sample_01.csv`.
- Whether to extract people from all 949 charters (about 326,000 words, 20 times the pilot, some
  6,000-7,000 mentions), and what views to build on them.
- Remaining places need the topographic literature (Pavleš, Dobronić, Buturac, Heller).

## 2026-12-08 - Second reading in place of a manual review

**Done**
- A separate agent read the 50 sample charters blind; disagreements settled against the Latin, and
  one page image.

**Decided**
- No manual review of the sample (user). Second-reading results are reported as agreement, not
  accuracy; corrections stay marked machine and unreviewed.

**Open**
- English (and Croatian) summaries of the other 899 charters against the Latin: the largest known
  weakness.

## 2026-12-08 - Summaries from the charter texts

**Done**
- All summaries rewritten (11 agents; a usage limit stopped two after their files were written).
- Database, checks and website switched to them; rule added to CLAUDE.md.

**Decided**
- Summaries come from the charter text, English first (user); newer editions keep their own.
- The editor's regest stays, shown as printed under ours.

**Open**
- Splitting faults and readings listed in `docs/review.md`.
- Categories still rest on the editor's regests and could now be redone from the new summaries.

## 2026-12-08 - Splitting faults, issuer and type of act

**Done**
- Fixed the splitting faults and readings the summary writers reported; updated those summaries.
- Reviewed issuer and type of act for all charters; rebuilt database and site.

**Decided**
- Only clear errors changed; judgement calls stay.

**Open**
- Places named still come from the editor's regests: a pass over the Latin awaits the user's decision.
- Footnotes of VIII/325 and VIII/452 listed by `validate.py` not examined.

## 2026-12-08 - Places named, from the Latin

**Done**
- 11 agents listed the places in all charters; 2034 names, 1077 on the map. Checks, rebuild, map and
  charter page looked at in the browser.

**Decided**
- Agents for this too (user). Names already identified were carried over; new ones were linked only to
  places already in the gazetteer.

**Open**
- Identify the new names (about 195 mentions have a likely modern name but no coordinates).
- Whether `origin` should be shown apart by default: parties' home towns now weigh heavily (Zadar).

## 2026-12-08 - Coordinates for the new names; commit

**Done**
- 100 places added and linked; rebuilt, checked, map looked at. Committed and pushed `new-views`.

**Decided**
- Engel and populus are consulted where an identification is unsure (user).
- The three texts copied from the 2014 and 2023 editions stay out of the public repository until
  their reproduction is cleared.

**Open**
- Clear the reproduction of those editions' texts.
- Unidentified names (many are field names) not yet searched in Engel, populus or the literature.

## 2026-12-08 - Permission for the newer editions' texts

**Done**
- Added the three texts with a reference file; committed and pushed.

**Decided**
- The user has permission to reproduce, provided everything is referenced. This replaces the "stay
  out of the repository" decision and the open item above.

**Open**
- Whether the same permission covers Engel's data (BTK) and Hungaricana images: asked.

## 2026-12-08 - Using Engel

**Done**
- Linked more names with Engel's identifications, cited on the charter pages; committed and pushed.

**Decided**
- Engel may be used and referenced; original CSV files are never committed. Hungaricana: links only
  (user).

**Open**
- Engel map layer: left aside for now (user).
- The exact citation BTK wants.

## 2026-12-08: Cheaper processing of the next volume
**Done**
- Reusable tools in `pipeline/`: `build.py`, `show.py`, `manual.py`, `page.py`, `text_checks.py`,
  `gazetteer.py`, `reading.py`, `batches.py`.
- `CLAUDE.md` reduced to the standing rules; the volume instructions moved into six skills, one per stage;
  state per volume in `docs/volumes/`.
- One `charter-reader` agent reads each charter once for summaries, places, issuer, act, sums and citations.
- Test on 50 charters of VIII and IX against the present data (itself machine readings, not a standard):

  | | issuer | act | our places found | its places we have |
  |---|---|---|---|---|
  | Sonnet | 45/50 | 37/50 | 85/96 | 84/91 |
  | Haiku | 42/50 | 35/50 | 82/96 | 76/95 |

  Sonnet's summaries matched in substance in nearly all (all 50 read). Haiku's, read in part, had real
  faults (IX/224 turns the tax reduction round; VIII/225 adds land in Dubrovnik) and ignored the name rules.

**Decided**
- The reader runs on Sonnet. The blind second reading stays as it was.

**Open**
- The stages have not yet been run end to end: Vol. X is the first real test, of the savings too.
- `text_checks.py` hits on VIII and IX are listed in `docs/review.md`, not yet read.
- Committed and pushed to `new-views`.

## 2026-12-08: Other books than the Codex diplomaticus
**Done**
- `/new-volume file-name.pdf`; state files in `docs/volumes/` are named after the PDF.

**Decided**
- The project will take other sources too (user).

**Open**
- The splitter, the IDs (`cdc-VV-NNNN`) and several file names assume CDC. Generalise them when the first
  other book is at hand, after its survey.

## 2026-12-08: Vienne or Vienna (VIII/27)
**Done**
- User noticed Zadar linked to both. VIII/27 moved to Vienna; VIII/28, dated the same way, was already there.

- Searched Google (user). Skorka 2013 puts the legate in Vienna from July 1302; cited on both charters.

**Decided**
- No longer marked doubtful.

**Open**
- Marek 2016 on the legation, not read (download needs the user's OK).

## 2026-12-08: Looking every charter up outside
**Done**
- Marek 2016 downloaded (user's Academia.edu account) and read: VIII/27 was written in Vienna.
- Skill `volume-search`, `pipeline/searches.py`, stage 6 in the book files.

**Decided**
- Every charter is checked on Google, Google Books, Academia.edu, Hrčak and Hungaricana (user).
- Articles are downloaded from the user's Academia.edu account (user); free downloads only.

**Open**
- No volume searched yet.

## 2026-12-08: Vol. X, stage 1 begun; editor's remarks out of the texts
**Done**
- Survey of Vol. X (Smičiklas 1912, HAZU, PDM); file renamed to `cdc_vol10_1332-1342.pdf`.
- Split 474 charters; no. 295 (number and date line lost in the OCR) recovered with a new splitter
  fallback, VIII and IX unchanged. OCR check 6.6% disputed.
- Notes moved out of the texts by hand (~200 rows); Cyrillic charters listed.
- The editor's remarks now leave the charter text for the footnotes, in all three volumes (682 by the
  build, 4 by hand); skill `volume-text` updated.

**Decided**
- "(Drugi rukopis)", "(Signum not.)", "(Slijedi listina …)" and the like are not charter text: they go
  to the footnotes, each with the words it stood before (user).

**Open**
- Vol. X stage 1 not finished: the scan sheets (138, about 9,000 words) are made but not read; stray
  diacritics, Ç/Q, unread dates. Details in `docs/volumes/cdc_vol10_1332-1342.md`.
- The anchors added to the footnotes (`— »…«`) are the project's, not the editor's; the site shows them
  as they are.

## 2026-12-08: Vol. X, stage 1 finished
**Done**
- Fresh scan sheets (the old ones were made before the notes moved), 138 sheets / 8,997 words, read by ten
  agents in parallel: 5,280 changed, 3,699 right, 17 unreadable. Strong flags of Vol. X 10,887 -> 2,210
  (2,003 of them in the Cyrillic charters).
- 33 `field_moves.csv` phrases updated to the corrected text; footnotes and remarks still in 14 texts
  moved; date lines and summaries left in seven texts moved, six dates in `document_overrides.csv`.
- Specks in Latin words, X/268 subscription, 66 parser flags closed. Build and validation clean.

**Decided**
- After `scan_check.py record`, rerun `flag_uncertain.py`: the flags are cleared there, not by the build.
- Readers get the exact words as a list as well as the sheet: the sheet font hides đ/d and accents.

**Open**
- 17 unreadable and 68 unlocated words, X/239 struck-through line, weak flags (`docs/review.md`).
- The readings are the agents', spot-checked, not proofread by a person.
- Next: stage 2 (dates), 151 dates differ from the text.

## 2026-12-08: Vol. X, stage 2 (dates and apparatus)
**Done**
- Date checker taught the 1330s–40s forms; X's differences 151 -> 19, all settled: 20 edition dates
  corrected (four misprints), 6 OCR/splitter faults in stored dates, 66 dates read by hand.
- Found that the PDF has printed pp. 157/158 swapped: X/102–104 were mixed up (IDs 103 and 104 held each
  other's texts). Splitter, OCR check and flags now read swapped pages in printed order; corrections carried.
- Hungaricana: 50 charters linked from 55 DL numbers. 60 links between charters. X/405 now from
  Halász–Miljan 2014 (their date, 23 September 1340, is the one the text gives).

**Decided**
- II kalendas martii in a leap year is 29 February (X/371–373; project conclusion).
- A cited date outweighs year style and indiction: X/87 stays 31 December 1333 because it carries acts of
  October and December 1333 (I had first moved it to 1332).
- The link check skips citing charters dated as a range.
- Sums of Vol. X wait for the stage-3 reading, which collects them anyway.

**Open**
- Footnotes filed with the following charter, possibly in 31 charters of VIII–X (`docs/review.md`).
- X/5, X/410 doubtful; X/470's DL number; other volumes not checked for swapped pages.
- Next: stage 3 (readings) of Vol. X.

## 2026-12-09: Vol. X, stage 3 (readings)
**Done**
- 7 reader agents read all 473 charters (halted once by the usage limit, resumed); X/405 by hand from
  Halász–Miljan. 474 summaries in English and Croatian, 79 with a doubt.
- Places: 52 added, 455 of 1,041 mentions on the map; 59 places of writing mapped.
- 99 sums in `prices.csv` (new unit: gold ducat); 2 links; categories checked, 18 confirmations given the
  act underneath; 49 archive and tradition values set from the source notes.

**Decided**
- Confirmations and transcripts take the act underneath when the text shows it, as in VIII–IX; the
  readers had used "Confirmation or transcript" for 40.
- Earlier sales quoted inside a charter, estimates and repeated pledges are not counted as prices.
- *Hobrouac* near Zadar stays unlinked and rivers stay off the map, as in Vol. IX.

**Open**
- 586 place mentions unidentified; 5 places of writing unmapped.
- About 40 dated notarial instruments cited in Zadar texts not entered as links (year style first).
- Summaries not reread against the Latin; Klaić 1972 not compared. Next: stage 4 (verification).

## 2026-12-09: Vol. X, stage 4 (verification)
**Done**
- Blind second reading of 50 charters of X; differences settled against the Latin (agreement table in
  `docs/review.md`).
- Found that the edition dates *medium quadragesime* by the Wednesday before Laetare; X/265 itself puts
  it on the Wednesday after. X/49 and IX/416 corrected; the date checker reads the term.
- Archive rules: the Posedarje, Körmend and Eisenstadt categories had never won against "arkivu
  grof/knez" (43 charters, all volumes); two false Zagreb matches removed. Statute book of the Zagreb
  chapter now a manuscript source. Place-of-writing parser fixed for three date lines.
- Five summaries corrected in both languages; X/97 reclassified.

**Decided**
- A charter that survives in a later transcript is a "New act" with tradition "Copy or transcript"; the
  second reader's instructions now say so.
- Mid-Lent (*medium quadragesime*) = Wednesday after Laetare (project conclusion from X/265).

**Open**
- X/120 statute inside the text; two places of writing unmapped. Next: stage 5 (publication) of Vol. X.

## 2026-12-09: Vol. X, stage 5 (publication)
**Done**
- Full build with Vol. X: checks passed, 1,423 charters and 379 places on the site.
- Only web change since the last commit is the ducat unit; looked at X/460 (HR) and X/338 (EN) in the
  browser, plural forms right, no console errors.

**Decided**
- No ducat price chart for now: the 34 rows show on charter pages (noted in `docs/review.md`).

**Open**
- Nothing committed (not asked). Next: stage 6 (literature search) of Vol. X.

## 2026-12-09: Vol. X, stage 6 (literature search), batch 1
**Done**
- 20 charters checked on all five sites (Google, Google Books, Academia, Hrčak, Hungaricana), every site
  logged; literature found for 14, Hungaricana links added for 6. Seventeen new literature entries.
- X/419: Ivančan 1904 and Ladić 2013 read; date flagged doubtful (1340 regest vs an original of 1342),
  summary corrected. X/117: *Wyhel* re-identified as Újhely (Sátoraljaújhely) from Engel's friaries.
  X/95: English summary corrected (St Maurus on Čiovo). X/422 places in Sáros identified after Engel.
- `gazetteer.py`: OpenStreetMap search now includes Slovakia and Romania.

**Decided**
- Academia downloads come as a ZIP with a desktop installer: only the PDF is extracted; the installer is
  never run. The paid "PDF pack" offer is declined each time.
- A lead not read is logged as `nothing` with a note, not `found`.

**Open**
- Doubts and unread leads listed in `docs/review.md` (Vol. X literature search, batch 1): X/419 date, X/390
  place (Turin or Vrana), X/415 places, X/410 day, X/291 reading.
- Ladić's identifications of the X/419 estates not entered as links. Git could not be run from this session
  ("dubious ownership"); nothing committed. Next: batch 2 of stage 6.

## 2026-12-09: Vol. X, stage 6 (literature search), batch 2
**Done**
- 20 charters (19 entries) checked on all five sites; every site logged. Literature for 16; Hungaricana
  links added for 7. Status: 40 of 474 Vol. X charters done.
- Found the Hungarian regest series Anjou-kori oklevéltár for 1333–1339: regests, archive numbers and earlier
  editions for 11 of these charters. XVIII, XXV and Supplementum II downloaded (REAL-MTAK, Szeged).
- X/158 redated to 17 May 1335 (dating clause; Anjou XIX no. 272). Brković 1990: the CDC Latin text of X/43
  misses a line. Hunyadi 2010 prints X/216. Jakšić 2000 identifies the Tršci and Bribir of X/54 and X/299.

**Decided**
- The user allows downloading the Anjou-kori oklevéltár volumes for 1332–1342 from REAL-MTAK without asking.
- The REAL-MTAK search page has a bot check (Anubis): not used; volumes are found through Google and fetched
  by their direct PDF address.
- Anjou volumes that are only on the Hungaricana Library are read there, a page at a time.

**Open**
- Doubts and unread leads in `docs/review.md` (batch 2). Three Academia downloads did not arrive (Chrome
  stopped further automatic downloads); not retried.
- Place links for Pačetin, Donje Psarjevo, Tršci, Bribir. Nothing committed. Next: batch 3 of stage 6.

## 2026-12-09: Vol. X, stage 6 (literature search), batch 3
**Done**
- 20 charters (17 entries) checked on all five sites; every site logged. Literature for 17; Hungaricana links
  added for 5. Status: 60 of 474 Vol. X charters done.
- X/37 redated to 9 January 1333 (dating clause; Anjou XVII no. 11). X/49 flagged doubtful: Anjou XVII and
  Tóth 2007 have 10/11 March, the project 18 March. Sebők 2005 confirms X/435's 30 April 1341.
- X/32: the convent is Pécsvárad (Kőfalvi 2000), not Várad; summary changed. Halász 2020 edits a 1342 sequel
  to X/348. Several places identified from the literature (Tvrdić, Brkiševina, Črešnjevo, Pardan, Csente,
  Zlonin, Žman, Zemunik, Dragotin), listed in `docs/review.md` (batch 3).
- Downloaded (Hrčak, Szeged; allowed without asking) into `sources/secondary/`: milcic2014, halasz2020,
  matijevic2008, pavles2017, toth2007, kofalvi2000, simicic2007, mazuran1995, skunca2021, ravancic2004 (.doc).

**Decided**
- The literature's identifications are recorded with the charter (`charter_literature.csv`) and listed for
  linking; place links are left for a separate step.

**Open**
- Doubts, place identifications and unread leads in `docs/review.md` (batch 3). No Academia download this
  session (three leads: 99505864, 801312, 83592189). Ravančić 2004 citation incomplete; Sebők 2005 URL only
  the host. Nothing committed. Next: batch 4 of stage 6.

## 2026-12-09: Vol. X, stage 6 (literature search), batch 4
**Done**
- 20 charters (12 entries; the nine tithe mandates of 22 August 1334 as one) checked on all five sites; every
  site logged. Literature for 18; Hungaricana links added for 9. Status: 80 of 474 Vol. X charters done.
- Anjou XVIII (local) has regests for 15 of them; Anjou XVII (X/70, no. 335) and XX (X/192, no. 185) read in the
  Hungaricana Library. Zichy I 416–417 is the earlier edition of X/70.
- Sorić 2008: Bavaç of X/90 is the islet Babac. Pavleš 2014 on Gorbonok (X/122, 131). Brdarić 1993 and
  Jakovljević 2015 on Mosina (X/115).
- Downloaded from Hrčak (allowed without asking) into `sources/secondary/`: hrcak50583 (Sorić 2008), hrcak336893
  (Brdarić 1993), hrcak468214 (Kampuš 1993), hrcak240587 (Jakovljević 2015).

**Decided**
- Anjou's differing readings (Gerche, Mykovteluke, count Nicholas) are recorded as doubts; the CDC text is
  not changed, since the print was checked on the scan and the originals were not seen.

**Open**
- Doubts, place identifications and unread leads in `docs/review.md` (batch 4). Downloads from podravina.org,
  epa.hu, core.ac.uk and morepress.unizd.hr were not made (not on the allowed list; Morepress has a bot check).
  Nothing committed. Next: batch 5 of stage 6.

## 2026-12-09: Vol. X, stage 6, batch 4 follow-up
**Done**
- With the user's approval, downloaded Podravina 10 (podravina.org) and Archivum Europae Centro-Orientalis 5
  (epa.hu) into `sources/secondary/podravina10/` and `dickenmann1939/`. Dickenmann 1939 cited for X/106
  (Chanow = Čanjevo); Podravina 10 only reviews a Pavleš article on the de Chanow family (lead).

**Decided**
- Nothing changed in the charters; the conflicting Chanow identifications are listed in `docs/review.md`.

**Open**
- Pavleš, »Dva srednjovjekovna posjeda uz potok Segovinu« not yet found. Nothing committed.
- Later: the user downloaded the Gorski arhiđakonat thesis (Novak 2011) into `sources/secondary/gorski_thesis/`;
  cited for X/114 (pp. 61, 73) and X/132 (p. 162; its 5 November date taken as a slip for 5 September).

## 2026-12-09: Vol. X, stage 6 (literature search), batch 5; Google Scholar added
**Done**
- 20 charters (17 entries) checked on six sites; every site logged. Literature for 16; Hungaricana links for 9.
- Anjou XXII–XXIV give regests for X/308, 351, 359–360, 376, 378, 384, 394, 395 (XXIV local, XXII–XXIII in the
  Hungaricana Library viewer, read from page images). Koszta 1998 identifies Grabroycha (X/359).
- Downloaded from Hrčak (allowed): hrcak17189 (Fabijanec 2001; OCR, broken text layer), hrcak248169 (Cepetić
  2015), hrcak16452 (Peković 2005), hrcak114246 (Pisk 2011), hrcak147794 (Sekulić 1990; OCR), hrcak469892
  (Dundović–Roša 2024), hrcak391965 (Nekić 2021), hrcak143114 (Marasović-Alujević 1985), hrcak115938 (Pavleš
  2008; text layer shifted, decoded).

**Decided**
- At the user's request Google Scholar is a standing sixth search site (`searches.py`, CLAUDE.md, skill);
  its PDF/DOC links are followed. The 80 charters of batches 1–4 need a Scholar pass.

**Open**
- Doubts, place identifications and unread leads in `docs/review.md` (batch 5). No Academia download; the
  unicath (Bećir 2022) and CEU (Nekić 2015) theses not downloaded (not on the allowed list). Nothing committed.

## 2026-12-09: Vol. X, stage 6, batch 6; eight more search sites
**Done**
- `searches.py` now has 14 sites (Hungaricana Library, CEEOL, JSTOR, Internet Archive, Google Books full view,
  Croatian repositories, ResearchGate/CORE, RI-OPAC) and `next --fresh`; CLAUDE.md and skills updated.
- Theses: Bećir 2022 from the user's Academia account (free download; the repository shows a certificate
  error). Academia sends a ZIP with an installer; only the PDF was taken out, and the installer was left in
  Downloads. Nekić 2015: the CEU address returns the new repository's home page, so it was not obtained.
  Petrović 2021 and Jakšić 1991, already in Downloads, were read and cited.
- Batch 6: 20 new charters on all 14 sites, all logged. Anjou regests read in the local XXIV/XXV and on
  Hungaricana Library (XVII, XXVI). Places identified from Škunca 2021, Ivšić 2014, Pavleš 2011, Pajur 2016.
- Downloaded from Hrčak: hrcak143182 (Hrg 1977; OCR), hrcak42243 (Škunca 2007 inventory), hrcak388457
  (Škunca 2021), hrcak114275 (Lenac-Brleković 2011), hrcak199478 (Brgles 2014), hrcak207678 (Ivšić 2014),
  hrcak118639 (Pavleš 2011), hrcak339940 and hrcak252642 (Pajur 2019, 2016).

**Decided**
- Charters of different dates may share one OR query on the rarer sites; the review notes the risk.
- Places are linked as doubtful where the literature disagrees (Vampsane) or the link is the project's own.

**Open**
- See `docs/review.md` (batch 6): unread leads, several needing the user's yes to download (Academia,
  unicath, darhiv, zir.nsk). The 100 charters of batches 1–5 still need the newer sites. Nothing committed.
- Later: the user downloaded Ovčar 2019, Škrinjar 2015, the Bibinje study (Anzulović), Brgles–Brozović Rončević 2011
  and Nekić's article. Copied to `sources/secondary/` (ovcar2019, skrinjar, bibinje_sela, brgles2011, nekic2015).
  The Nekić article had no text layer and was OCR'd in English. Cited for 18 Vol. X charters. Open points are in
  `docs/review.md`: X/13 Rakovec or Rakitovec, X/26 year, the Anzulović volume, the Nekić thesis.

## 2026-12-09: Vol. X, stage 6, batch 7; local tools for repeated work
**Done**
- `searches.py next 20 --volume 10` (without `--fresh`) gave the 20 charters of batch 1; searched on the nine
  newer sites. Seven done; Internet Archive full text hung and RI-OPAC showed an Anubis bot check: both logged
  `blocked`.
- Read: Anjou XVII, XXIII (Hungaricana Library), XVIII, XXV (local); Burić 2009 and Kekez 2008 (downloaded from
  Hrčak, allowed). Cited for X/10, 76, 87, 117, 350, 352, 361, 422. Anjou XXIII confirms the project's 13 Nov 1339
  for X/352.
- At the user's request repeated local work became tools: `pipeline/pdfgrep.py`, `searches.py known|batch`.

**Decided**
- A job that repeats often becomes a local script (rule in CLAUDE.md and memory); never one that queries the
  search sites.
- An anti-bot page (RI-OPAC's Anubis, Hrčak's search check) is treated like a CAPTCHA: stop and log `blocked`.

**Open**
- `docs/review.md` (batch 7): newer editions of the tithe registers (MVH I/1, MREV II) not compared; Ljubić's
  edition of X/87's inserts; unread leads; Archive and RI-OPAC to repeat for these 20. Next batch should use
  `--fresh`. Nothing committed.


## 2026-12-09: Vol. X, stage 6, batch 8; OCR inside pdfgrep
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/58, 59, 66, 68, 72, 77, 82, 88, 92, 93, 100, 102, 104, 105, 107,
  109, 119, 130, 133, 139, searched on all 14 sites and logged (280 rows). RI-OPAC answered this time.
- Literature found for 13 of them; 7 have nothing beyond the CDC. X/119's text now from Lučić 1977 (newer
  edition), checked against OCR. Summaries corrected for X/77, 107, 119; places and an X/68–X/111 link added.
- Downloaded from Hrčak (allowed): Stipišić 2002, Klarić 1935, Lučić 1974, 1975 and 1977, Frančić–Žagar
  Szentesi 2008, Frančić 2012 (in `sources/secondary/hrcak*`, not committed).
- On the user's question, OCR of scanned PDFs moved into `pdfgrep.py`: done once by Tesseract, cached, and no
  longer read page by page in the conversation.

**Decided**
- OCR'd hits are marked `(OCR)` and are a first reading: check the passage on the page image before citing.

**Open**
- `docs/review.md` (batch 8): Cremošnik 1939, Inchiostri 1929, Antonić's thesis, a CEEOL lead, X/59 summary.
  Nothing committed.

## 2026-12-09: Vol. X, stage 6, batch 9
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/143, 144, 145, 146, 152, 154, 155, 156, 159, 169, 178, 179, 184,
  186, 188, 190, 197, 198, 200, 201, logged on all 14 sites (225 lines).
- Anjou XIX and XX read in the Hungaricana Library viewer from its hidden text layer (copied into the page and
  read as text), so no page images had to be read. Regests cited for 16 charters.
- Read: Pavleš 2024 (downloaded from Hrčak, allowed), Novak 2011, Ternovácz 2019, Kekez 2011, Anjou XVIII and
  XXIV (local). X/188 redated to 27 February 1336. Six place names linked, three places added. Eleven
  Hungaricana links.

**Decided**
- Hungaricana records that cannot be told apart (same date, same Liber privilegiorum) are linked only where
  one record per charter remains, marked probable; otherwise left out (X/178).

**Open**
- `docs/review.md` (batch 9): Zombothel's county, Gergus/George, X/186's Grubogna place mention, unread leads
  (Jerković 2017, Koszta 1998, Academia files for X/184). JSTOR, RI-OPAC and Internet Archive to repeat for these
  20. Nothing committed.
- Later the same day (user's yes): Gavrilović 2025 and Kekez 2010 downloaded from the user's Academia account
  (free tier; the $1 PDF pack declined; only the PDFs taken from the ZIPs, installers not run, left in
  Downloads). Gavrilović cites X/184 (125 n. 17, 130) and dates it 6 January; the dating clause gives
  7 January (confirmed in `date_checks.csv`). Kekez 2010 stops before 1336: nothing specific, not cited.

## 2026-12-09: Vol. X, stage 6, batch 10
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/202, 205, 209, 213, 220, 223, 228, 229, 230, 235, 240, 244, 255, 268,
  270, 277, 283, 284, 286, 288, logged on all 14 sites (280 lines). Grouped OR queries for the site searches.
- Anjou XX, XXI and XXII regests read for 8 charters in the Hungaricana viewer; Hungaricana links for 4 more.
- Read: Hilje 1995 and Dundović 2025b (downloaded from Hrčak, allowed), Pavleš 2014, Pálosfalvi 2014, Petrović 2021,
  Heller 1978, Škrinjar 2015, Pisk 2011, Hunyadi 2010, Klarić 1935, Anzulović (all local). 24 citations added.
- Places added: Kloštar Podravski, Pašijan, Koprivnički Bregi, Csókakő; 10 place names linked.

**Decided**
- X/202 kept at 5 August (St Dominic) against Anjou XX's 4 August, flagged until a calendar source is cited.

**Open**
- `docs/review.md` (batch 10): the X/202 date, Gorbonok (Kloštar vs Kalinovac), the X/270 DL number, Vidal and
  other unread leads; Scholar blocked for X/255, 268, 284. Nothing committed.

## 2026-12-10: Vol. X, stage 6, batch 11
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/289, 292, 293, 294, 296, 298, 301, 302, 311, 321, 322, 325, 331, 334,
  336, 337, 339, 340, 341, 343, logged on all 14 sites (280 lines). Begun 2026-12-09, finished after the usage reset.
- Anjou XXII, XXIII and LII regests read in the Hungaricana viewer (text layer); Hungaricana links for 4 charters.
- Read: Kosanović 2013, Majnarić 2005 (OCR'd locally, broken text layer), Nikolić Jakus 2018, Lokmer 2015, Dokoza
  2015 and a Zadar merchant article (all from Hrčak, allowed), Novak 1954 (web), Mažuranić, Ortvay and Porčić's summary
  (Google Books), Hrnčić 1941 (Hungaricana Library), the State Archives in Zadar's online regests; Anzulović and Heller
  (local). 24 citations; 3 place links, 2 new places.

- After the user's yes: Bartulović et al. 2022 downloaded from ResearchGate (the Rijeka repository showed a robot
  check, not bypassed) and Pavičić 1968 from Hrčak; both cited for X/334, 339.
- The user downloaded the five blocked leads; read: Nekić 1997, Jurinić 2021, Vručina 2023 cited; Grbavac 2008 and the
  Zadar mercator article gave nothing for this batch.
- The user found Porčić 2017 free on the SANU repository: X/337 now uses its text (no. 55). The book covers 20 more
  charters of Vols. VIII–X; saved to memory as an important book.
- Then, at the user's request, took Porčić's texts over for 23 more charters (VIII/18, 19, 66, 79, 284, 439, 469; IX/125,
  177, 217, 227, 231, 236, 249, 363; X/69, 97, 99, 174, 204, 222, 369, 383). The book's Cyrillic is in a font without a
  Unicode map: wrote `pipeline/porcic.py`, which maps glyph ids to letters (from a glyph sheet), rebuilds word spaces,
  marks struck-through words [[ ]] and interlinear ones \ /, drops footnote markers. Dates changed after Porčić for
  8 charters; 15 summaries rewritten; the build's high flags fell from 4405 to 2576 (OCR flags of the replaced texts).

**Decided**
- IX/363 goes back to 14 December 1328: its receipt is for tribute due on St Demetrius's day just past, so the
  printed 'septembris' cannot be right; the earlier correction to September was a mistake.
- X/204 and X/222 take Porčić's ranges (1332–1344, 1331–1345), stored by the first year and flagged doubtful.
- X/301 redated to 29 September 1368 (user asked to check it): Nicholas of Lendva became ban only in 1343
  (Zsigmondkori oklt. V index) and the archbishop John of Kanizsa, one of the sons acting, was born about 1350
  (Végh 2006). Engel's genealogy itself not seen.
- The State Archives in Zadar's online regests count as a source (archive finding aid) and are cited by number.

**Open**
- `docs/review.md` (batch 11): the X/340 seller's name; X/337's Nerodimle not linked; Scholar blocked for all 20.
- Porčić take-over: Cyrillic checked only by eye (no Cyrillic OCR model); places in the newly readable Cyrillic texts
  not yet recorded; four mixed texts keep the CDC Latin note. Nothing committed.

## 2026-12-10: Vol. X, stage 6, batch 12
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/204, 222, 345, 346, 349, 354, 356, 358, 363, 367, 379, 385, 399, 404,
  406, 420, 421, 425, 426, 428, logged on all 14 sites (280 lines); Scholar blocked (CAPTCHA) for all 20.
- Anjou XXIII read in the Hungaricana viewer (text layer: the `.text-layer` element), XXIV and XXV locally: 8 regests.
  Hungaricana links for 7 charters (X/349 only probable).
- Read: Dobronić 1952, Heller 1978, Hrg 1977, Pavleš 2014 (local); Dokoza 2015, Žugaj 1996 (Hrčak; Žugaj downloaded),
  Jurinić 2021; Pleše 2011 and Pisk 2011b (Academia, downloaded by the user; also cited for X/394). 20 citations, 4 new literature entries; Velike Sredice added and linked for Zredahel (X/349).

**Decided**
- X/349 stays 15 October 1339: the text has two date clauses (5 September at Čazma, 15 October at Ivanić); Anjou XXIII
  dates it by the first. Noted in `date_checks.csv`.
- X/426: 24 February 1341 confirmed (Zadar year from 25 March); the copy is of 20 July 1342 (scan), not 22.
- X/345's grantees are the Paulines (hermits of the order of St Augustine), as Dobronić and Jurinić say.

**Open**
- `docs/review.md` (batch 12): Tupal's place; X/426 »see« vs »Holy See«; Kernyn unlocated; unread leads (Glavnica tithe registers, Bogović, Ječmenica). Nothing committed.

## 2026-12-10: Vol. X, stage 6, batch 13
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/1, 3, 4, 6, 7, 8, 11, 12, 14, 15, 429, 444, 445, 455, 456, 457, 460,
  467, 471, 474, logged on all 14 sites (280 lines). Local PDFs searched first (Anjou XXV thesis, Ternovácz 2019,
  Bibinje, Škrinjar, Žugaj, Ivšić).
- Downloaded from Hrčak (allowed): Ivić 2016, Gulin 1988, Tolić 2016, Kampuš 1990, Begonja–Nikolić Jakus 2019.
- 19 citations, 10 new literature entries; Hungaricana links for X/3, 8, 14, 456, 457, 467; Wenzel ÁÚO XII no. 551
  prints the Petrina privilege that X/445 transcribes; places Stupin (X/6) and Pridisinc (X/456), both doubtful.

**Decided**
- X/444's Ostrovica stays the one by Bribir (the diocesan-consent clause; Radoslav a Bribir Franciscan), flagged.
- X/456 summary: Golub son of Elywer (Oliver); the coin left as printed (»veronensium«) with the regests' reading noted.

**Open**
- `docs/review.md` (batch 13): X/456 coin, X/467 original vs the 1353 copy, X/6 CORE lead and Birin 2006, unread
  leads (Šarić-Šušak 2013, Anjou XXVI no. 94). Scholar blocked for all 20. Nothing committed.
- Later: on the user's yes, downloaded Strukić 2025 (Moravče thesis) and Bekić et al. 2017 (St Nicholas in Zadar);
  both read and cited (X/467, X/15). The user downloaded Gunjača, Tiniensia II (the CORE PDF) and Ćirković 1964:
  cited for X/6 and X/474. Decided: name works in full when asking the user for them.
- Read Anjou XIX no. 733 and XXVI no. 94 (X/457, X/467: DL 35850 is the original; summary corrected), and the
  St Nicholas register (HR-DAZD-339, the user's download): 26 charters cited; five date differences noted, not acted on.

## 2026-12-10: Vol. X, stage 6, batch 14
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/17, 19–29, 31, 39, 40, 48, 52, 57, 60, 61. Local PDFs first (Mirnik 2020,
  Kampuš 1993, Lučić 1974 found there), then the browser. Logged only what was searched (about 100 lines); Scholar
  blocked for all 20. Downloaded from Hrčak (allowed): Dujmović 2018, Benyovsky Latin 2021.
- 17 citations, 9 new literature entries; Anjou XVII regests for X/57 and X/61; Hungaricana links for X/57 (2) and
  X/61 (probable); places Stupčanica and Novska (both new, doubtful) for X/22, 27.

**Decided**
- X/29 dated 15 August 1332 (the ban's act, Stojanović 1929 no. 51); the edition's 23 October is the Dubrovnik copy.

**Open**
- `docs/review.md` (batch 14): Stojanović's text not yet taken over (needs a Cyrillic OCR model); the sites not
  searched for this batch; unread leads (Truhelka 1897, Štefan 2018, Istorija Bača thesis, Fejér VIII/3, Anjou XVI).
  Nothing committed.

## 2026-12-10: Vol. X, stage 6, batch 15
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/31, 48, 52, 62, 63, 64, 65, 67, 69, 71, 73, 74, 75, 79, 81, 83, 85, 86,
  89, 91. Local PDFs first (Anjou XVIII, Kampuš 1993, Jerković–Vručina 2017), then Anjou XVII in the Hungaricana viewer,
  Hungaricana Archives by DF number and date, Google, RI-OPAC. 81 lines logged; Scholar blocked for all 20.
- 17 citations (Anjou XVII ×10, XVIII, Kampuš 1993 ×4, Jerković–Vručina 2017, HBL »Calcina«), 1 new literature entry,
  11 Hungaricana links.

**Decided**
- X/73 stays 16 July 1333 (the printed »17. kalendis augustii«), flagged doubtful: Anjou XVII reads XVI Kal. (17 July).

**Open**
- `docs/review.md` (batch 15): X/71 date of Louis's confirmation, X/62 archive, X/63 Remete?, the Šibenik
  Diplomatarium links, unread leads (Rad JAZU 49, Vručina, Škreblin, Acta Albaniae I). Most sites not searched for this
  batch (Books, Academia, Hrčak, CEEOL, JSTOR, full view, repositories, ResearchGate). Nothing committed.
- Later, on the user's yes: downloaded Tkalčić 1879 (Rad JAZU 49, from DiZbi) and Vručina 2022 (Academia, free tier;
  the paid »PDF Pack« declined); both read and cited (X/74, X/89). Vručina ascribes X/89 to the bishop: noted, not changed.

## 2026-12-10: Vol. X, stage 6, batch 16
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/94, 96, 97, 99, 103, 108, 110, 111, 112, 113, 118, 120, 134, 135, 137, 138,
  140, 142, 147, 148–149. Local PDFs first (Anjou XVIII: regests for 7; Porčić 2017 no. 54 for X/108), then Hungaricana
  by DF number (5 links), Google for 5, Hrčak (Strika 2006, downloaded: allowed). 12 lines logged.
- X/108 text replaced by Porčić's edition (from the original); summary rewritten from it. MES III no. 358 found for X/111.

**Decided**
- Nothing changed in dates. X/134 flagged: indiction 2 in October points to 1333.

**Open**
- `docs/review.md` (batch 16): X/134 year, X/94 sender (Anjou: Charles I), MES III text for X/111 not taken over,
  unread leads. Most sites not searched for this batch, and nothing at all outside the local PDFs for the Zadar deeds
  and X/97, 99, 108, 118, 134. Nothing committed.

## 2026-12-10: Vol. X, stage 6, batch 16, second pass
**Done**
- The 13 other sites for the same 20 charters. Finds: X/108 (Acta Albaniae I no. 777, JAZU Rječnik II, Šidak 1981,
  Krešić 2016), X/113 (Farlati VII 552), X/120 (Vručina 2022, 2023), X/147 (Anjou XIX no. 174, Vručina 2023, Hungaricana
  29846). 195 lines logged; build checks passed.

**Decided**
- Dobrušta (pl-1308) left near Prizren, which fits Acta Albaniae; no dates changed (X/113 and X/147 agree with ours).

**Open**
- Blocked: Scholar (all 20), Hrčak search (5), zir.nsk.hr. Some sites still open for X/94, 111, 112, 118, 134, 135,
  140, 142. Downloads waiting for a yes (listed in `docs/review.md`, batch 16). Nothing committed.

## 2026-12-10: Vol. X, batch 16 downloads
**Done**
- Downloaded with the user's yes and read: Ćulibrk 2021, Grčević 2019, Miroslavić 2020 (repositories), Ječmenica 2010
  (Belgrade repository), Nikolić Jakus 2008 (Academia, free tier; paid offer declined), Villanti (Trieste; the user saved
  it by hand past the Cloudflare check). 11 citations recorded, including X/163, 225, 271, 286, 442 outside the batch.

**Decided**
- Ćulibrk's »sv. 8., no. 271« is read as X/271 (pages and number fit Vol. X).

**Open**
- Jerković 2017 (X/147). Nothing committed.
- Later: Rilović 2026 (saved by the user) read; 9 citations; her dates for X/82, 148, 186, 286 differ from the
  edition's and are noted in `docs/review.md`, not acted on.


## 2026-12-15: Vol. X, literature search batch 17
**Done**
- Batch 17 (X/150–180, 20 charters): all 14 sites logged (280 lines). Anjou XIX regests for 13 charters; Hungaricana
  links for 9; 28 citations (new: Karbić 1991, Minieri Riccio 1883, Yver 1903, Tkalčić 1886, Antolković 2020).
- Place Tordas added (X/164); X/166 places linked; X/150 summary corrected. Downloaded Karbić 1991 from Hrčak.
  Build checks passed.

**Decided**
- X/164 Tordus = Tordas and X/166 Globochicha = Globočec linked as doubtful. The 4 May 1335 grant to Ban Mikac's wife
  Elena (Minieri Riccio) is noted, not added as a charter.

**Open**
- Yver's page number; Tkalčić's article title; the X/180 parallel records; unread leads and downloads needing a yes
  (`docs/review.md`, batch 17). Nothing committed.
- Later: with the user's yes, downloaded and read Marijan 2026 (X/167: Thernoch = Trnovec, Turopolje; citation and a
  doubtful link to the Turopolje area). Forțiu 2017 did not download (Arad server timeout); still open.


## 2026-12-15: Vol. X, literature search batch 18 (first pass)
**Done**
- Batch 18 (X/181–217, 20 charters never searched): 137 site lines logged; only X/181 has all 14 sites. Anjou XX regests
  and Hungaricana links for 10 charters; 23 citations (new: Pavleš 2006, Halász 2009, Vidal's Benedict XII letters).
- X/181 is the 1303 letter of Benedict XI (VIII/59), printed again under 1335 from Farlati: flagged doubtful and linked.
- Places Prozorje, Bliznafew, Tršci added; six place names linked. Downloaded Halász 2009 (Szeged) and Jakšić 2000
  (Hrčak). Build checks passed (the X/181–VIII/59 double printing is reported, as expected).

**Decided**
- X/181's date is not changed; the identification with VIII/59 is the project's own and marked doubtful.
- Jovan Oliver (X/199) not recorded: the only source read was Wikipedia.

**Open**
- The sites left for the other 19 charters; unread leads (Ostojić 1966, HBL Lovro, Pirivatrić 2013,
  »Dubrovčani u Kotoru«); the article quoting X/215 (`docs/review.md`, batch 18). Nothing committed.
- Later: with the user's yes, downloaded Weisz 2013 (REAL-MTAK) and read it. It confirms Szentmárton = Prozorje. It also
  led to Anjou XX no. 203: the X/189 Pécs report also exists dated 24 April 1336. X/189 is flagged doubtful (two dates)
  and the date is not changed.

## 2026-12-15: Vol. X, literature search batch 18 completed
**Done**
- Finished the sites left for batch 18 (109 log entries). 13 of the 20 charters now have all 14 sites. The other 7
  lack only the Hungaricana Library, which was down (504).
- New literature: Fermendžin 1892 (X/185, 217), Eubel 1913 (X/185, 217), Halász 2014 (Kalnik officials, X/214),
  Gulin 1983 (Požega chapter, X/189, 206), Ivančan 1933 (X/208, 211). Koszta 1998 is now also cited for X/180 and 189.
  Downloaded from Hrčak: Halász 2014, Gulin 1983, Ivančan 1933 (kept); other files checked and deleted. Build checks
  passed.

**Decided**
- Google showed a CAPTCHA, so Google, Books and Scholar were stopped. Following the user, DuckDuckGo was used instead
  (Bing challenged as well), and each line says which engine was used. From now on, searches are spaced out.
- Koszta's Vaska-Szentmárton for X/189 is noted, not followed (the Požega report says »Zagrabie«).

**Open**
- Hungaricana Library for X/183, 193, 194, 196, 203, 207, 215. The X/189 dates (Gulin: Požega reported on 24 April?).
  Leads needing a yes for download (`docs/review.md`). Nothing committed.

## 2026-12-15: Vol. X batch 18, leads read
**Done**
- Read Maliković 2007 (SCIndeks) and Ladić & Budeč 2007 (Academia.edu, free download): nothing on X/194. Both files deleted.
- The Trogir canons lead was Bećir 2021 (already local, no mention of X/215). Bećir 2022 gives Petar Desse Petrova and
  his brother Ivan (»Gracia«), recorded for X/215 as the project's own identification.

**Decided**
- Academia.edu's free download came as a zip with an installer. Only the PDF was taken out; the installer was neither
  extracted nor run, and the zip was deleted.

**Open**
- The Požega thesis (hrstud:2374) is behind a robot check: the user would have to save it by hand.
- Evening retry of the Hungaricana Library for the seven charters: the home page loads, but searches give 504 or hang.
  Logged `blocked` again; `library` stays open for X/183, 193, 194, 196, 203, 207, 215.

## 2026-12-15/16: Vol. X literature search, batch 19
**Done**
- `searches.py next 20 --volume 10 --fresh`: X/218, 219, 221, 224, 225, 226, 227, 231, 232, 233, 236, 237, 238, 239,
  241, 242, 245, 247, 248, 251. All 14 sites are logged for all 20 (129 log lines, many for several charters).
- X/232 redated from 1337 to 18 March 1437 after Korać 2013 (the will of Jelena, widow of Vuk Hranić). The indiction
  agrees, and the summary has been corrected.
- New literature (6): Adamček 1980, Petrić 2010, Korać 2013, Bracanović 2019, Salopek Bogavčić 2022 and Rački 1872.
- `charter_literature.csv`: 27 rows added. Besides the six new works they cite Anjou XX and XXI, Pavleš 2014 and 2024,
  Halász–Miljan 2014, Vručina 2023, Jakšić 2000, Bartulović 2022, Novak 1954 and Škunca 2007.
- Hungaricana image links for 9 charters.
- New places: Varaždinske Toplice (pl-1339) and Orljavica (pl-1340, doubtful).
- Downloaded from Hrčak and kept: Petrić 2010, Korać 2013 and Bracanović 2019.
- Also downloaded from Hrčak: Lovrić–Berdica 2012 and hrcak101361 (no text layer). Petrić 2009 was deleted.
- Build checks passed after merging two duplicate image rows and dropping one duplicate literature key.

**Decided**
- The Rački 1872 extract dated 1335 is the grant (X/151), not the payment (X/245), so X/245 is not flagged.
- Aryauicha (X/223 and X/233) is linked to the Čeh family's Orljavica at Lipovac. This is the project's own
  identification and is marked doubtful.
- Hrčak (robot check) was searched through DuckDuckGo site searches, as in batch 18. CORE (bot check) was not used.

**Open**
- The X/238 newer edition (Anjou XXI no. 173) still needs OCR of its page images before it can replace the CDC text.
- The X/189 dates. See also the leads in `docs/review.md`, batch 19. One of them, *Ó-magyar olvasókönyv* on REAL-EOD,
  needs a yes before it can be downloaded.
- Nothing committed.

## 2026-12-16: X/236 and X/239, newer edition
**Done**
- After the user's yes, downloaded Jakubovich & Pais, *Ó-magyar olvasókönyv* (1929, 92 MB) from REAL-EOD to
  `sources/secondary/jakubovich_pais1929/`.
- Its no. XXXI (pp. 149–153) now gives the text of X/239 and of the inserted mandate X/236. I transcribed it from the
  page images and checked it against a Tesseract reading.
- Recorded in `editions.csv`, `edition_texts` (and README), `literature.csv` and `charter_literature.csv`. Summary
  hashes refreshed; X/236 date confirmed by hand. Build and validate pass.

**Decided**
- The long s is printed as s and the editors' || line marks are left out (noted in `editions.csv`). The run-together
  words (admetamterream) are kept as the edition prints them.

**Open**
- The date checker still counts X/236 as differing (it reads »XXXmo Septimo« as 1330). Nothing committed.

## 2026-12-16: Hungaricana Library retry for batch 18
**Done**
- Searched the Library for X/183, 193, 194, 196, 203, 207 and 215; nothing on them. All 14 sites are now done for 117
  Vol. X charters.

**Open**
- Batch 20 (`searches.py next 20 --volume 10 --fresh`). Nothing committed.

## 2026-12-21: Vol. X literature search, batch 20
**Done**
- Searched 20 charters (X/252–274) on 13 of the 14 sites. The Internet Archive full-text search did not answer and
  is logged `blocked`. Local PDFs searched first (Ternovácz 2019 for X/256, Heller 1978 for X/265).
- The Hungaricana Library (Anjou XXI) has regests for X/253, 254, 256, 265, 266, 267 and 269. X/253's original survives
  (DF 251 995); the CDC printed the Liber privilegiorum copy. Hungaricana archive links recorded for six charters.
- Read and cited: Živković 2012 (X/252), Škunca 2007 (X/257), Marasović-Alujević 2022 (Brač leases), Heller 1978 and
  Lončarić 2003 (X/265), Ćošković 2013 HBL (X/266, 269), Bogović 1983, 1988, 2015 and Bolonić 1973 (X/272–274).
- Downloaded from Hrčak to `sources/secondary/`: bogovic1988, bogovic2015, bolonic1973, loncaric2003, hrcak423186
  (Marasović-Alujević), hrcak335102 (Koprivnica do 1356, nothing on X/265), cepetic_granice (nothing on these).
- Build checks pass; only the known X/181–VIII/59 double printing is reported.

**Decided**
- Peturkegoricha (X/265) is linked to Koprivnički Bregi, marked doubtful. This placing is the project's own.
- X/266: the year is flagged doubtful, not changed (Anjou XXI prints »MoCCCo [VII]«).
- X/272–274: 7 January 1338 is confirmed. Bogović's 1983 date (1337) is recorded as a divergent opinion.
- That Bunaliza = Bolica (X/252) is noted in review only, as the project's own inference.
- Bulk searches for the low-yield sites (CEEOL, JSTOR, ResearchGate, repositories, full view) were combined across
  charters, as in batch 19.

**Open**
- Internet Archive retried the same day: it works, but each full-text search takes about a minute. Found Brozović
  1978 (X/265: Koprivnica's market right, Peturkova Gorica), Ivančan 1933 (X/266), Ostojić 1964 (Brač leases) and
  Theiner I (X/272–274). All 14 sites now done for all 20 (Vol. X: 137 complete).
- Downloads approved and read the same day: Krstić 2016, Živković 2011 (whole Istorijski časopis 60), Paunović 2023
  (nothing on 1337), A. Vidas 2015 (Academia.edu; only the PDF taken from the zip, the bundled »Academia Library
  Setup.exe« not opened; the paid »PDF Pack« offer declined). Cited for X/265, X/252 and the Brač leases.
- J. Vidas 2021 thesis: Dabar shows a robot check; left for the user to download by hand.
- Nothing committed.

## 2026-12-21: Process review; Anjou matching script
**Done**
- Looked at the search log (4,275 lines): finds per search are highest on the Hungaricana Library (47%), Hungaricana
  (45%), Google (43%) and Hrčak (30%), lowest on RI-OPAC (4%) and JSTOR (2%). 137 of 1,423 charters have all 14 sites,
  all in Vol. X.
- Git's `safe.directory` set for D:/codex (the user's yes); `git status` works again.
- New `pipeline/anjou.py` (`match`, `show`, `list`). It reads 655 of the 664 regests in Anjou XVIII and 429 of the
  ~443 in the XXV thesis (Supplementum II's lettered entries are read too). Vol. X: 70 candidates for 47 charters
  (41 by the CDC number cited in the regest); 8 of the 47 cite no Anjou volume yet. Vol. IX: 4 (3 charters),
  Vol. VIII: 3 (3 charters), all weak (Supplementum II only).
- Check against what is already recorded: of the 39 Vol. X citations of Anjou XVIII/XXV, 35 are found. The other 4
  are not misses of the matcher: X/68 and X/178 cite a related regest, X/456 and 457 are beyond the end of the
  local XXV thesis (no. 443).

**Decided**
- The CSVs hold numbers and dates only, no regest text, so they can be committed.
- A DL/DF number held by more than two charters or regests (Liber privilegiorum, DF 283 555; Diplomatarium
  Sibenicense, DF 289 135) counts only with the same day and a shared name.

**Open**
- Not read yet (leads only): X/14 (XVIII no. 514, DL 36231), X/93 and 95 (XVIII no. 38, cites CDC p. 146 without a
  number), X/330 and 432 (Supplementum II), X/424, 432, 439, 440 (XXV thesis, cited by CDC number).
- Only three Anjou PDFs are local. Other volumes covering 1301–1342 locally would make the script cover the
  best-yielding source for Vols. VIII and IX too.
- Nothing committed.

## 2026-12-21: The other process suggestions
**Done**
- `searches.py next` prints the CEEOL, JSTOR, ResearchGate/CORE and RI-OPAC searches once for the batch:
  combined queries from the two rarest names of each charter, five charters a query.
- `searches.py blocked`: Vol. X has Scholar blocked and never retried for 121 charters, RI-OPAC for 40, the
  Internet Archive for 38, JSTOR for 20, repositories and Hrčak for 5 each.
- `searches.py todo` with `data/manual/user_tasks.csv`, seeded with the 5 open hand jobs found in `review.md`
  (theses hrstud:2374 and unizd:6916, Rilović on zir.nsk.hr, CORE 14464070, RI-OPAC's bot check).
- `check_dates.py` reads »XXXmo Septimo« (X/236 now agrees). `zip_pdf.py` tested on a made-up zip: it took the PDF
  (dropping the folder path), and left an .exe and a false .pdf unopened.

**Decided**
- The user agreed to the once-per-batch rule for the four sites (CLAUDE.md and the skill changed). Each charter is
  still logged for each site.

**Open**
- Retry Scholar for the 121 Vol. X charters, spaced out. The 5 user tasks. Nothing committed.

## 2026-12-21: Vol. X literature search, batch 21
**Done**
- 20 charters (X/275–323, the next unsearched), all 14 sites logged (280 entries, 41 finds). Details in
  `docs/volumes/cdc_vol10_1332-1342.md`, batch 21.
- Anjou-kori oklevéltár XXII (1338) and XXIII (1339) read in the Hungaricana Library for nine charters. Three originals
  in the Academy archive found in the Hungaricana catalogue by date (X/304, 312, 323); X/323's original was unknown to
  the edition, which printed the Liber statutorum copy.
- X/275 date corrected to 29 January 1338 (override and date check); X/319 confirmed. X/297 linked as answering X/284.
- Literature: Petrić 1996, Pavleš 2022 (both downloaded from Hrčak earlier in the session), Nikolić in *Naš jezik* 34;
  citations from Petrović, Bećir, Begonja, Begonja–Nikolić Jakus, Kampuš, Koszta, Pisk, Brozović. Also downloaded:
  Piti 2022 (Acta Historica, Szeged; nothing for this batch).
- User task 5 (RI-OPAC's bot check) closed: it answers again. Task 6 added: Hrčak's robot check.

**Decided**
- Answer to the user: `anjou.py match` compares only with the three local Anjou PDFs (XVIII, the XXV thesis,
  Supplementum II). It does not check which years they cover and never goes online, so »no leads« for 1338–1339 meant
  nothing to compare against. Those volumes are read on the Hungaricana Library, as the skill says.
- Bećir 2021 reads X/297's John Castrafoci and Gaudius Stojše as the bishop's proctors; the text makes them the
  commune's syndics. Both readings are recorded; ours is marked as the project's.

**Open**
- Proposal: `anjou.py match` should list the batch's charters whose year no local Anjou volume covers, so the
  Library step is not skipped.
- 80 Vol. X date lines use feria or feast days; `check_dates.py` checks only their year. X/275 was off by one day.
- Retry Hrčak (user task 6) and the Internet Archive (single-word queries, about a minute each) for batch 21.
- Downloaded after the user's yes: Matijević Sokol 2014, *Studia diplomatica* (FHS, cited for X/287) and Škreblin 2024
  (Academia.edu, a plain PDF, no zip; the $1 »PDF Pack« offer declined; cited for X/321, nothing on X/323).
- An attempt to load pdf.js from a CDN into the FHS PDF page was refused by the permission check; not retried.
- Nothing committed.

## 2026-12-21: Secondary literature from local copies
**Done**
- Listed the folder (1,231 PDFs, DjVu, EPUB, RAR and ZIP files; about 6,500 TIF/JPG scan pages) and read the opening
  pages of the likely items (text layer or OCR). Most of it is late antique, Byzantine and early medieval Europe.
- Copied to `sources/secondary/` at the user's word: `nekic2015_thesis` (the CEU thesis wanted for X/308 and 351),
  `karbic2000` (Šubići, 85 CDC VIII–X charters cited), `benyovsky2009` (Trogir), `stipisic_samsalovic1959` (inventory of
  the Academy archive's charters to 1437, TIF scans OCR'd into one PDF). Recorded in `review.md`.
- Also copied, at the user's word: `niermeyer`, J. F. Niermeyer, *Mediae Latinitatis Lexicon Minus* (Leiden: Brill,
  fascicle edition), 1,252 TIF pages without OCR; each file name carries the page's first headword (e.g.
  »Medi1137 xenodo.tif«), so a word is found by name order. The year of this printing is not on the title page read.
- Then, at the user's word, everything in the »Found and left in place« list below was copied too (50 files and
  folders, none missing): CDC I (Stipišić–Šamšalović 1967, 294 JPG pages plus its RAR, not compared) to
  `sources/primary/cdc_vol01_stipisic_samsalovic1967/`; the rest to `sources/secondary/`, one folder per work
  (e.g. `oxford_latin_dictionary` 2,189 TIF, `engel2001`, `gunjaca_ispravci`, `margetic`, `palaeography`). None has
  been OCR'd or cited yet.
- README: says the aim is the whole Middle Ages, not the 14th century (the user's correction).

**Decided**
- The project covers all medieval centuries over time (user, 2026-12-21), so the folder was also searched for
  earlier periods. Found and left in place (not copied):
  - Editions and narrative sources: Stipišić–Šamšalović, CDC I (1967; JPG pages in `S\`), Kukuljević, *Jura regni*
    and *Acta Croatica* (Google scans), Kos, *Gradivo za zgodovino Slovencev* II (801–1000), Thomas Archdeacon,
    *Historia Salonitana* (2003 ed.), Klaić 1967 *Historia Salonitana maior*, Gligo–Morović, *Legende i kronike*
    (1977), Mályusz–Kristó's commentary on Thuróczy (*Chronica Hungarorum* II.1), Lučić, *De regno* (translation),
    Dölger, *Regesten der Kaiserurkunden* 2.
  - Diplomatics, seals, inscriptions: Gulin 1998, *Royal seals of the Árpád dynasty*, *Sigilla regum* (2001), Zmajić
    (heraldry), Čremošnik 1958–59 (Bosnian rulers' seals), Wolfram, *Intitulatio* I–II, Jarrett–McKinley 2015
    (early medieval charters), Delonga 1996 (Latin inscriptions of early medieval Croatia).
  - Histories: Gunjača, *Ispravci i dopune* I–II, Budak 2001 and Milošević 2000 (Carolingians), Goldstein 1997
    (Zvonimir), Margetić (several), Steindorff 1984 (12th-c. Dalmatian towns), Ivanišević (Trogir to 1097),
    Ostojić II–III, Lakić 2001 (Šibenik), Kosztolnyik (Árpád Hungary, two books), Engel, *Realm of St Stephen*,
    Curta 2006, Klaić, *Srednjovjekovna Bosna*, Barada, *Starohrvatska seoska zajednica*, Krekić 1980, Praga.
  - Reference: Niermeyer (*Mediae Latinitatis Lexicon Minus*, 1,252 TIF pages), *Oxford Latin Dictionary* (TIF),
    Blaise, *Lexicon latinitatis medii aevi*, Cappelli, Bischoff and Derolez (palaeography), Šimunović
    (onomastics), Antoljak (sources guide), *Pregled arhivskih fondova i građe RH*.

**Open**
- Read the Nekić thesis for X/308 and 351; cite Karbić 2000 and Benyovsky 2009 where they discuss the charters.
- Check the 1959 inventory against Vols. VIII–X (originals, unprinted transumpts); its OCR is unchecked.
- Not looked at: the 19 RAR archives and most TIF folders beyond one or two sample pages.
- Nothing committed.

## 2026-12-21: Vol. X literature search, batch 22
**Done**
- `searches.py next 20 --volume 10 --fresh`: 21 charters (X/326–373) on all 14 sites, 302 log entries (31 found,
  13 blocked). Details in `docs/volumes/cdc_vol10_1332-1342.md` (batch 22) and `docs/review.md` (batch 22).
- New literature: `jelic1898`, `anjou_supp2`, `seletkovic2018`, `brkovic1991`, `lucic1979` (not seen),
  `fabijanec2004`, `markovic_ratac`, and the first citation of `stipisic_samsalovic1959` (X/368, no. 467).
- Hungaricana links for X/330, 333, 335, 371–373. User task 7 added (Jerković thesis, robot check).
- Downloaded from Hrčak (allowed without asking): Jelić 1898, Novak 1954, Bracanović 2019, Seletković 2018, Brković
  1991, Fabijanec 2004, Galović 2012 and 2023 (no 1339 act in either).
- `pdfgrep.py` OCRs pages with a broken font encoding (Fabijanec 2004 had only symbols in its text layer).

**Decided**
- DuckDuckGo's HTML search ignores `site:` joined with OR; the grouped CEEOL and ResearchGate/CORE queries went through
  Google instead.
- digitale-sammlungen.de (MDZ, Bavarian State Library) was tried (user's question): its full-text search answered in
  seconds and has old editions and histories (Theiner, *Acta Bosnae*, Pucić, Klaić 1882, Du Cange). The user decided
  to add it as a site searched once per batch (`mdz`). It misreads `(A B) OR (C D)`, so `next` gives it single rare
  Latin name forms. Batch 22 searched on it: only the CDC's own sources (Nagy AO III, Hazai okmánytár V, Theiner,
  Pucić). All other charters now lack `mdz` (status: all 15 sites done 15).

**Open**
- X/362 joins three acts (15 Aug 1339; 9 Feb 1340 twice): split or date per part.
- X/335 place identifications (Seletković after Ćuk) to link; X/328 name form on the scan.
- Retry the Internet Archive for batches 21–22. Leads not read are listed in `docs/review.md` (batch 22).
- The background search of all local PDFs for batch 22's names was stopped while it was still OCR'ing (only targeted
  `--in` searches were done). Nothing committed.

## 2026-12-21: Vol. X literature search, batch 23
**Done**
- `searches.py next 20 --volume 10 --fresh`: 20 charters (X/374–405) on all 15 sites, grouped sites once for the
  batch. Details in `docs/volumes/cdc_vol10_1332-1342.md` (batch 23) and `docs/review.md` (batch 23).
- `anjou.py` now also reads Anjou XXIV (1340), which was local but not in its file list: regests for 16 of the 20.
- Hungaricana links for X/380, 381, 391, 392, 397, 398, 400–403. New literature: Popić–Bećir 2020, Janeković Römer
  2019, Bećir 2021b, Lučić 1969 (downloaded from Hrčak, allowed without asking). Also cited Bećir 2022, Jakšić 2000,
  Kampuš 1993, Škrinjar 2015 from local copies.
- X/396: date note `doubtful` (Piti: after 21 August 1340; the CDC's 26 June is the editor's). Stored date kept.

**Decided**
- The Belegno name was dropped from the MDZ query: a common Venetian surname (839 hits with it, 10 without).

**Open**
- At the user's yes: downloaded and cited Batelja 2012 (darhiv), Karbić 2008 (Academia.edu, free tier; the paid pack
  was declined) and Birin 2009 (pilar.hr). The Korođski thesis (Dabar) showed a robot check: the user saved it by hand
  (Brkanić 2026, task 8 done); cited for X/386, where it identifies Ladislaus de Newna as Ladislaus Čeh of Levanjska.
- X/386 place identifications from the Anjou XXIII index (Dersfolua = Drzevce) to check and link.
- Internet Archive full text still failing (batches 21–23). Nothing committed.

## 2026-12-21: Vol. X literature search, batch 24
**Done**
- `searches.py next 20 --volume 10 --fresh`: 20 charters (X/407–450) logged on all 15 sites (300 lines), grouped
  sites once for the batch. Details in `docs/volumes/cdc_vol10_1332-1342.md` (batch 24) and `docs/review.md` (batch 24).
- X/427: newer edition Lučić 1977 no. 18 (`edition_texts/cdc-10-0427.txt`, `editions.csv`), OCR-checked on the scan.
  Summary and place quote now follow Lučić's readings (Gerdanus Desenit, Çubrianus Dobroeuit, Pod Ostre berdo).
- Anjou XXV regests read on the Hungaricana Library for X/446–449 (the local PDF stops at no. 443); ZsO VII no. 176
  for X/448's 1419 transcript. Hungaricana links for X/416, 424, 432, 439, 446, 447.
- New literature `andric2010`, `koszta2007`, `fabijanec1999`, `szeberenyi2012`, `szeberenyi2012b`, `heller1977`,
  `skok1926`, `petkovic2006`, `zsoklt7`. PDFs downloaded from Hrčak and Szeged (allowed without asking).

**Decided**
- MDZ: »Olvir« (an Old Norse name, 281 hits) and »Stefanello« (a common Italian name) dropped from the queries.
- Google's robot check stopped the repositories, full view, CEEOL and ResearchGate searches. Bing showed a challenge and
  DuckDuckGo ignored the site words, so these are logged `blocked` and not worked round.

**Open**
- X/447 and X/424: the CDC and the archive disagree on original or copy; flagged in `docs/review.md`.
- X/438: Popić & Bećir 2022 may redate the Trogir council decision; Academia download to ask for, then `volume-dates`.
- Places of the batch to link with `gazetteer.py` (list in `docs/review.md`). User tasks 9 (CORE) and 10 (Dabar) added.
- The user asked whether Bosnian and Serbian sites are searched: they are not, as sites of their own (see report). Nothing committed.

## 2026-12-21: batch 24 downloads (the user's yes) and X/438 redated
**Done**
- Downloaded and read: Popić & Bećir 2022 (Trogir council edition with introduction), Nikolić Jakus 2026, Begović 2023
  (all from Academia.edu, free tier; the $1 PDF pack was declined each time), Giamboni 2025 (eScholarship, through the
  browser: scripted download refused), Maléth 2020 (PTE), Ribi 2020 (MTAK).
- Newer edition texts for X/387, 389, 438 from Popić & Bećir 2022, docs. 48–50, OCR-checked (a Cyrillic »е« in the PDF text
  layer replaced). X/438 redated to 15 May 1342 after the editors (`document_overrides.csv`, date note `corrected`), with
  the `volume-dates` rules checked (Trogir Christmas style does not affect May; indiction X fits 1342).
- X/389 summary: the vote is 34 to 32 in the edition (CDC 24). Place quotes of X/387, 389 now »Tragurii«.
- Cited: `popicbecir2022`, `nikolicjakus2026`, `begovic2023`, `giamboni2025`, `maleth2020`; `rilovic2026` row for X/442
  extended (an accidental overwrite of that row was put back with the old pages and wording).

**Decided**
- The editors' redating of X/438 is followed: two independent reasons (indiction and the count's first record) against
  the printed year in Lučić's copy. Benyovsky's »Barbarigo from 1341« is not followed (it may rest on this act).

**Open**
- X/432: Reg. Vat. 129 fol. 120 (Maléth) or 219v–220v (Hungaricana).
- Giamboni's Routledge chapter on Pelegrina (2025) not read. Nothing committed.

## 2026-12-22: Vol. X literature search, batch 25 (the last 15)
**Done**
- `searches.py next 20 --volume 10 --fresh`: the last 15 charters (X/451–473) logged on all 15 sites (225 lines), grouped
  sites once for the batch. Every charter of Vol. X has now been searched. Details in `docs/volumes/cdc_vol10_1332-1342.md`
  (batch 25) and `docs/review.md` (batch 25).
- Anjou XXVI read on the Hungaricana Library (not local) for X/464, 470, 472; Anjou XXV for X/452. Hungaricana links for
  X/451, 452, 470.
- New literature `klaic1904`, `fraknoi1863` (X/469, MDZ) and `fejer8_7` (X/463). Novak 1954 downloaded from Hrčak (cited
  for X/451); local copies cited: Stipišić & Šamšalović 1959, Jakšić 1991, Novak 2011, Heller 1980b, Szeberényi 2012,
  Bećir 2021 and 2022, Petrović 2021.
- Place Marija Bistrica added (pl-1341); X/470 Raphanoch linked to it as doubtful (Heller).

**Decided**
- MDZ: »Nicolinus« (a printer) and »Saracha« (a Ragusan family) dropped from the query.
- X/451's place (Vis, not Hvar) and its inner date of 1369 are flagged, not changed; X/470's DL number (35851, not 852)
  is flagged, as DL numbers have no override.

**Open**
- Internet Archive full text still not answering (batches 21–25). Retry the blocked sites (`searches.py blocked`).
- Leads not read and the duplicate key `piti2007`/`anjou26`: see `docs/review.md`. Nothing committed.


## 2026-12-22: Vol. X, retry of the blocked searches
**Done**
- `searches.py blocked --volume 10`, each blocked site retried once in the browser: JSTOR (20), CEEOL and ResearchGate (20),
  RI-OPAC (40 + 20), Hrčak (25), repositories (13), Google Books full view (17), Scholar (110 of 121). All logged.
- Search fault found and fixed: Google returns nothing for `site:X (A B) OR (C D)` when one group has no hits, and RI-OPAC
  has no OR. `searches.py` now gives CEEOL, ResearchGate and RI-OPAC single rare names, and `blocked SITE` prints a
  site's addresses. The CEEOL/ResearchGate searches of X/326–373 and RI-OPAC of X/407–450 were redone.
- `pdfgrep.py` now OCRs pages whose text layer is shifted capitals (Halász 2009).
- Downloaded from Hrčak (allowed): Kampuš 1993, Novak 2008, Pisk 2011b, Halász 2009 (bans' charters), Nekić 2021,
  Ančić 2013, Radovan 1978. Cited: Halász 2009 (18 charters), Nekić 2015 thesis (8, local), Gulin 1983 (10), Petrović
  2021 (4), Kampuš 1993, Novak 2008, Pisk 2011b, Karbić 2008, Nekić 2021, Škrinjar 2015 (X/033, 212).

**Decided**
- Dates given differently in the literature (Halász for X/187 and X/467, Kampuš for X/321) are flagged, not followed.
- Halász's p. 58 n. 150 (»CD 10, dok. 120« for a charter of 1353) is a slip and not used.

**Open**
- Internet Archive (117 charters) still not answering, Scholar (11) behind a robot check: user tasks 11 and 12.
- Darhiv leads for X/441–442 downloaded on the user's yes: Novosel 2018 (17th-century Zadar, not cited); the other
  is Begonja 2017, already local (`begonja_thesis/`; my duplicate removed) and cited for X/441. Read now for all of
  Vol. X: newly cited for X/023, 052, 060, 281, 382, 388, 436.
- X/190–201 »Gergus«: George or Gregory. Leads not read, listed in `docs/review.md`. Nothing committed.

## 2026-12-22: process improvements (the user's request)
**Done**
- `manual.py set` guard (no silent overwrite; `--replace`), `searches.py have` (duplicate check before downloads),
  `pipeline/cites.py` (which charters a local PDF cites), `pdfgrep.py` OCRs a second kind of garbled text layer.
- `volume-search` skill: new tools, »read a work once for the whole volume«, query rules learned today, and »one job per
  session, then `/clear`« (the other stage skills already end so). CLAUDE.md tools list updated.
- First use of `cites.py` on today's works: Halász 2009 appendices (+14 charters), Kampuš 1993 (+7), Nekić 2015 (X/170).

**Decided**
- Skills cannot run `/clear`; they end by telling the user when to clear.
- Ambiguous references (bare numbers, page boundaries) are listed with every reading; the passage decides.

**Open**
- Run `cites.py` over the other local works already cited for Vol. X (and VIII, IX) to catch charters they cite but we
  do not. Nekić 2015 »no. 156« doubtful (`docs/review.md`). Nothing committed.

## 2026-12-22: Vols VIII–X, the cited works read for every charter they refer to
**Done**
- `cites.py --volume 8 9 10 --cited` (new): 94 of the 247 works cited for Vols VIII–X have a local PDF named by their
  key; each was read for references to all three volumes. About 1,200 candidates, read in eight packets by readers
  (petrovic2021; the Academy inventory, Stipišić 2002, Novak 1954; Kekez 2011, Kampuš 1993; Hungarian works; Dalmatian
  works; 22 smaller works; Nekić's thesis; list references) and the leftovers by me. **790 citation rows** for 572
  charters (VIII 303, IX 330, X 157) from 41 works; the X/368 inventory row corrected on the scan.
- `cites.py` reads much more now (see CHANGELOG); its false readings fell from ~1,560 to the rejected ones. The key
  `nekic2015` is the thesis (`nekic2015_thesis/`), not the article in `nekic2015/`.
- Flags: date doubts from the literature in `date_checks.csv` (VIII/023, 109, IX/088, 247, 248, 437, X/182; IX/010 checked
  and confirmed, 12 May); VIII/422 place (Vasvár?) and IX/165 summary (Colossae/Rhodes, not Kalocsa) doubtful.
  Everything else the readers noticed is in `docs/review.md` (section »Vols VIII–X: charters that works already cited
  refer to«).
- Skill `volume-search` and CLAUDE.md: `--cited` documented.

**Decided**
- A wrong number in an inventory entry whose page, date and place all fit (VIII/230, 463) is cited with the slip stated;
  a slip that points to another charter by content alone (Halász »CD IX. 362«, Kekez »dok. 340«, Nekić »no. 156«) is not.
- Process notes (»not in the list«) never go into `used_en/used_hr`, which are public.
- The volume-dates checks of the doubts above are left for that stage; nothing was redated.

**Open**
- 153 cited works have no local PDF named by their key (some may be local under another name): not swept.
- All open items are one checklist (»Open — to check«, 11 items) at the head of the `review.md` section, including
  the 153 works not swept. Added afterwards: IX/180 date doubtful (St Agatha 1325 was a Tuesday, so the Wednesday is
  6 February, not the edition's 7th) and a summary doubt on VIII/457 (Novak). Nothing committed.

## 2026-12-22: Vols VIII–X, the nine flagged dates settled (volume-dates)
**Done**
- IX/180 → 6 February 1325: St Agatha 1325 was a Tuesday.
- IX/088 → 14 October 1322: read on the original DL 49 620 (Hungaricana image, »secundo Idus Octobris«); link saved.
- VIII/109 → 6 June 1291: Wenzel, *Magyar diplomacziai emlékek* I (1874; Internet Archive text) prints the mandate twice,
  nos. 95 (1291) and 125 (1306), with the same register reference, so VII/28 and VIII/109 are one document. The year
  follows Kekez 2011. Link `same` to VII/28, whose text I did not see (Vol. VII is not local); Wenzel no. 95 stood in for it.
- IX/437 → 1324: the count, judges and councillors it names are the curia of March–May 1324 (Bećir 2022, appendix).
- Kept: VIII/023 (Kekez misreads »quondam banus« in VIII/10, where Stephen acts in person; Nekić 2015 agrees), IX/247–248
  (Kekez gives no reason; IX/248 has year and regnal year 1326), X/182 (Karbić does not redate it; year from Lucius).

**Decided**
- IX/437 stored with the year only: the month (May, Bećir) is likely but not in the text.
- »Quondam banus« in a living person's act means former ban: an author's »late« is checked against the act itself.

**Open**
- VIII/109's year rests on Kekez's historical argument; the Angevin register was destroyed in 1943. Not checked against
  the printed VII/28.
- The build's double-printing problem X/181 against VIII/59 (Benedict XI/XII) predates this session.
- Nothing committed.

## 2026-12-22: Vols VIII–X, places of issue VIII/422 and X/414, summaries IX/165 and VIII/457
**Done**
- VIII/422 → Vasvár (new issue place pl-0071): the act is the Vasvár chapter's own (St Michael »de Castro ferreo«), as the
  Academy inventory files it; the edition's Pécs comes from its note on the 1340 transcript. Summary doubt cleared.
- IX/165: Balian »olim archiepiscopo Colosensi« = formerly archbishop of Rhodes (Petrović 2021); Kalocsa had Ladislaus in
  1324 (IX/311, 428). Both summaries corrected, doubt cleared.
- VIII/457 read in the Latin: Radin is the one buyer, half in his own name and half in Daniel Galisić's. Novak's reading
  (Ivan sells half for Daniel) does not fit »ementi«. Summary kept, the name corrected (Radin, not Radina), doubt cleared.
- X/414 »Magnalak« linked **doubtfully** to Madžarevo (Magyarlak, Engel 2KÖ31; new pl-0072, OSM coordinates): Križevci
  county fits the ban's itinerary (Koprivnica 21 Oct 1340, Virje 4 Feb 1341). Engel 2021 cited. Build clean (the X/181 –
  VIII/59 problem is older).

**Decided**
- A chapter's act is placed at the chapter's seat when the text names the chapter and nothing else gives a place.
- A settled summary keeps no doubt text: a filled doubt is shown as an open doubt on the page.

**Open**
- X/414: Magyarlak not yet found in a 14th-century source; Nagylak (Csanád) not ruled out; the 1344 transcript
  (DF 230476) would show the reading. Remaining checklist items in `docs/review.md`. Nothing committed.
- Later: X/414's transcripts on Hungaricana (DF 230476, images 1 and 3) looked at. The 1328 and 1340 dating clauses are there
  (St Gall; after St Martin, »… quadragesimo«), but the place name falls on a crease or the dark fold in both photographs:
  not readable. Madžarevo stays doubtful; `review.md` and the place note updated.

## 2026-12-22: Vols VIII–X, Kekez 2011's differing readings checked in the Latin
**Done**
- VIII/278, VIII/342, IX/288, IX/353 read against Kekez 2011: our summaries stand in all four (the chapter, not the
  bishop, writes VIII/278; »duximus largiendas … cumulamus« is a grant, not a remission; IX/288's priest goes as witness,
  and St John and Paul is 26 June; IX/353 is a pledge, not a renunciation). IX/353's summary filled out (one-year pledge
  as surety for the son-in-law Petar son of Henrik; the pledgees named; the king's man). Each Kekez row now says what the
  text shows, marked as the project's reading.
- X/312 »Bypouch« added as a place named, linked **doubtfully** to Lipovec near Samobor (pl-1218): the edition's index
  (»fortasse Lipovac«) and Kekez agree, but the B- is unexplained, and Dickenmann 1939, 51, has a stream Bipovac on the Una
  near Kostajnica. Dickenmann cited for X/312. Build clean except the old X/181–VIII/59 problem.

**Decided**
- An army »subtus castrum« shows where the army stayed, not who held the castle: Kekez's »Lipovac in the ban's hands«
  is left as his conclusion.

**Open**
- Bipovac on the Una not looked for in other medieval sources; the ban's 1338 campaign not traced. Next on the list:
  Halász 2009b appendices II/III for X/014, 074, 078, 115, 235, 241, 265; Bećir 2022 tables; IX/315, VIII/121 dates.
  Nothing committed.

## 2026-12-22: Vols VIII–X, Halász 2009b appendices II and III
**Done**
- Read appendix II (inventory of the bans' surviving charters, pp. 72–76) and III (charters known only from mentions,
  pp. 88–89) on the page images; the PDF's text layer is unreadable font garbage.
- Entries added to the existing halasz2009b rows of X/014, 074, 078, 115, 235, 241, 265 (the seven listed) and of X/120,
  152, 167, 219, 230, 236, 287, 351, 431, which also lacked them (16 rows). Appendix III's lost acts are named in the rows
  of the charters that mention them (X/115 one, X/235 three, X/241 one, X/265 seven).
- New row: IX/139 = II.1.4 (17 January 1324, Križevci; she cites Kukuljević's Jura regni I 110, the edition I 101).
- Every date and place she gives for Vol. IX–X agrees with the edition. Her DL 33 582 for X/236 and 241 (II.2.30–31)
  differs from DL 33 583 in her III.2.19 and the edition; noted in both rows. Build clean except the old X/181–VIII/59.

**Decided**
- III.2.13's »CD X. 308« (the page where no. 235 starts, archive DL 34 010 the same) is recorded in the X/235 row with the
  slip stated: page, archive and context all point to that charter.

**Open**
- Entries II.1.6–7 (Sopron 1325, Zakan 1325) and III.1–III.2 items marked »nondum editae« have no CDC charter; not looked
  for elsewhere. Next on the list: Bećir 2022 tables 2 and 3; IX/315 and VIII/121 dates. Nothing committed.

## 2026-12-22: Vols VIII–X, Bećir 2022 appendix tables 2 and 3
**Done**
- Read the Curia table (appendix 2) and the consuls table (appendix 3), PDF pp. 316–351 (printed 292–327); the text layer
  is good. Every »CD, VIII/IX/X, dok. N« there was listed with its table row: 19 references, all to charters that already
  had a becir2022 row (VIII 4, IX 8, X 7), 18 of them already giving the table page.
- X/215: the row said Bećir does not cite the will; table 2 (p. 299) does, for the judges of November 1336, who are the
  four named in the will's dating clause. Row corrected. X/342 and X/364: PDF pages replaced by printed ones.
- No new rows. The fear that the tables held many unread charters came from cites.py's candidate list, not the tables.

**Open**
- The tables' other sources (Monumenta Traguriensia, Notae, OIL, Lučić 1673, Statut, Listine) are not matched to CDC
  charters; that would be the project's own identification, by date and judges. Checked only »Listine I 515« (May 1322):
  no Vol. IX counterpart. Next on the list: IX/315 and VIII/121 dates, X/181–VIII/59. Nothing committed.

## 2026-12-22: Vols VIII–IX, dates of IX/315 and VIII/121 checked again
**Done**
- Both were already corrected (`document_overrides.csv`, `date_checks.csv`); checked again (volume-dates). IX/315: »XIII.
  kalendas aprilis, pontificatus nostri anno tertiodecimo« of John XXII (crowned 5 Sept 1316, year 13 = Sept 1328 – Sept
  1329) = 20 March 1329; the edition's source note cites »reg. an. XIII«. VIII/121: »X. kalendas maii … Clementis V. anno
  secundo« = 22 April 1307. Both kept.
- The Petrović 2021 rows (who follows the edition: 23 April 1307, 20 March 1328) now say so and give the project's date.

**Open**
- Theiner, Mon. Slav. Mer. I no. 228 is not local; not seen. Last item on the list: the double printing X/181–VIII/59.
  Nothing committed.

## 2026-12-22: X/181 and VIII/59, the double printing settled
**Done**
- X/181 redated to **23 December 1303** (`document_overrides.csv`, `date_checks.csv` now »corrected«). It is Benedict
  XI's letter to the Dominicans on the nuns of St Mary de Altaripa (VIII/59, original in Zadar), printed again from
  Farlati V 95 under Benedict XII. The text and the clause »Datum Laterani, X kal. ian., pontificatus nostri anno primo«
  are the same; Benedict XI was crowned 27 Oct 1303 and was in Rome until spring 1304, while Benedict XII, crowned at
  Avignon on 8 Jan 1335, never resided at the Lateran, and Vidal finds no register copy for him.
- The `same` link to VIII/59 is now certain; X/181's summary names Benedict XI (the edition's Benedict XII noted).
- The build's last problem is gone: »checks passed«.

**Decided**
- A double printing with a surviving original and an identical dating clause is redated without waiting for a third
  witness when the other pope could not have issued it at that place.

**Open**
- Benedict XI's register (Grandjean) and Ostojić 1966 not seen locally. The list from the earlier pass is done.
  Nothing committed.

## 2026-12-22: Vol. X, blocked sites retried again
**Done**
- One test query on each blocked site. Google Scholar: robot check on the first query (11 charters). Internet Archive
  full text: still »Searching…« after 30 s (117 charters). Neither list run; both logged `blocked` (128 lines).

**Decided**
- No further retries until the user has done tasks 11 (Scholar robot check) and 12 (does archive.org full text work in
  their browser).

**Open**
- User tasks 1–4, 7, 9, 11, 12, 13. Nothing committed.

## 2026-12-22: Vol. X, the last 11 Scholar searches
**Done**
- The user cleared the Scholar robot check; X/060, 079, 089, 222, 339, 385, 457, 460, 467, 471, 474 searched (16
  queries, English and Croatian), logged `nothing`: only works already cited, or local works (Kampuš 1993, Vručina
  2023, Nekić 2015 thesis, Nikolić Jakus 2026, Brković 1990) that `cites.py`/`pdfgrep` show do not cite them.
  User task 11 done.

**Open**
- Leads not read: Porčić 2018 (X/222); Krešić 2016, Miroslavić 2020, Antunica 2020 on Ston and Rat (X/474, whose
  »Punte« is flagged doubtful). Internet Archive still blocked for 117 charters (user task 12). Nothing committed.

## 2026-12-22: X/474, the Ston and Rât leads
**Done**
- Krešić 2016 (local, hrcak247028, printed p. 81, n. 66) and Miroslavić 2020 (local) read: both give the 1333 grants of
  Ston and Rât (Serbian king, then Ban Stephen II) with a yearly tribute of 500 perpera, after Ćirković 1964 p. 92,
  which is already cited for X/474. Neither mentions the 1342 payment: no new rows.
- Antunica 2020 thesis (Dabar, hrstud:2434): robot check; user task 15 (task 14 replaced: it carried a guessed first name).

**Open**
- »Punte« in X/474 stays flagged doubtful; the identification with Stonski Rât rests on Ćirković. Porčić 2018 (X/222)
  not read. Nothing committed.

## 2026-12-22: X/222, Porčić 2018
**Done**
- Scholar showed its robot check again; the user cleared it. Porčić, »The Dubrovnik Corpus of Serbian Imperial
  Documents as a Source for Chancery Research«, Initial 6 (2018) 73–99, downloaded from REFF (reff.f.bg.ac.rs) with the
  user's yes to `sources/secondary/porcic2018/`. It covers only Porčić 2017 nos. #62–#90 (1346–1371); X/222 (no. 48)
  is not mentioned, and `cites.py` finds no Vol. X charter. Logged `nothing`; no literature row.
- On the way, DuckDuckGo also showed a challenge and the REFF repository shows a human check on its landing pages
  (the direct PDF link worked).

**Open**
- Useful later only for charters of 1346–1371 (a future volume). Nothing committed.

## 2026-12-22: X/474, Antunica 2020
**Done**
- The user saved Dolores Antunica, »Značaj Stona i stonske solane u Dubrovačkoj Republici« (BA thesis, Zagreb: Fakultet
  hrvatskih studija, 2020); moved to `sources/secondary/antunica2020/`. Read pp. 2, 5–6: Pelješac was called Stonski
  Rat, in Latin »Puncta Stagni«; Ban Stephen II's charter (15 Feb 1333, Srebrenik) gave Dubrovnik only Rat for 500
  perpera a year (after Taljeran and Beretić). She does not mention the 1342 payment.
- `literature.csv` (antunica2020), `charter_literature.csv` for X/474 (the identification marked as the project's own),
  X/474 »Punte« linked to pl-1068 Pelješac. Logged under repositories; user task 15 done. Build: checks passed.

**Decided**
- The link stays flagged doubtful: no source names this payment; the match rests on the name and the 500-perpera tribute.

**Open**
- Foretić, »Kada je i kako Stonski Rat došao pod vlast Dubrovnika?« (Antunica's main source) not seen. Nothing committed.

## 2026-12-22: the Internet Archive answers, slowly
**Done**
- The user said the Internet Archive works. Tested again: the full-text search for »Bossiglina« answered after about
  60 s (128 results). The earlier »blocked« calls gave up at 30 s. User task 12 closed; the `volume-search` skill now
  says to wait 60–90 s.

**Open**
- The 117 Vol. X charters logged `blocked` on the archive are to be searched again (about a minute each). Nothing committed.

## 2026-12-22: Vol. XI surveyed (stage 0)
**Done**
- The Vol. X Internet Archive retry (117 charters) was started and stopped at the user's word: skipped for now,
  nothing logged; the charters stay `blocked`.
- The user added Vol. XI (Smičiklas 1913, HAZU dizbi record 197007, PDM). Renamed to
  `sources/primary/cdc_vol11_1342-1350.pdf`; state file `docs/volumes/cdc_vol11_1342-1350.md`. Same layout as
  VIII–X, text layer present, 749 PDF pages, contents list nos. 1–487 (485–487 additions), printed p. 1 = PDF p. 12.
  Vol. X ends 11 July 1342, Vol. XI begins 21 July 1342: no overlap.

**Decided**
- IDs `cdc-11-NNNN` (CDC rule).

**Open**
- Stage 1 (`volume-text`) next, in its own session. Vol. X Internet Archive retry still open. Nothing committed.

## 2026-12-22: Vol. XI text (stage 1)
**Done**
- Split Vol. XI: 487 charters, none missing. The splitter now skips the upper-case »DODATAK« heading (it lost
  485–487), ignores the blank PDF p. 645 (its text layer repeats 417) and accepts a bracketed year in the date line
  (417 had merged into 416). VIII–X re-split identically.
- `ocr_check.py`: 12,007 of 203,563 words disputed (5.9%). 244 `field_moves.csv` rows take source notes, footnotes,
  endorsements, sheet marks and »Slijedi« tails out of the texts; 135, 163, 470 dated on the scan.
- Ten agents read 8,072 flagged words on 124 sheets (about 1.1M tokens in all): 4,630 changed, 3,360 right,
  7 unreadable. Strong flags 9,375 -> 1,534 (1,443 in the eight non-Latin charters).
- Fixed after recording: 51 move phrases written on the old words; a double join (440); the row order for 137 and
  399, which had sent the rest of both texts to the footnotes; Cyrillic answers that `scan_check.py record` had
  turned into Latin look-alikes (5); 14 specks and misreadings; 174's chirograph letters »A B C«.
- `02_build_db.py` applies corrections to footnotes as well. Build and `validate.py`: passed (only summaries missing).

**Decided**
- The Cyrillic line under 415's footnotes belongs to 417 (seen on PDF p. 559) and is dropped from 415.

**Open**
- See »1. Text« in `docs/volumes/cdc_vol11_1342-1350.md` and »Vol. XI« in `docs/review.md`. Stage 2 (`volume-dates`)
  next, in a fresh session. Nothing committed.

## 2026-12-22: Vol. XI dates and apparatus (stage 2)
**Done**
- `check_dates.py` extended (1350, »XL, tercio«, more feasts, »Datum feria …«); `01_split.py` takes the first date of a
  range and odd day punctuation. VIII–X: more dates read, no new differences; re-split changed only stored dates.
- Vol. XI: 76 differences -> 11, all settled (18 corrected, 10 confirmed, 9 doubtful); 23 overrides; 55 read by hand.
  Five Clement VI letters a year off; XI/31 is the Senj–Babonić peace of 1243 (CDC IV no. 162, Kekez 2011).
- Porčić 2017 taken as newer edition for nine charters (agent, about 230k tokens); from it XI/418 -> September 1348,
  XI/452 doubtful, XI/9 and 10 noted as copies of 1340 and 1341 charters.
- 46 links; Hungaricana 8 of 73 DL numbers.

**Decided**
- Dubrovnik register copies (XI/9, 10) stay dated by the copy; the earlier charter's date goes in the note.
- XI/18 and 20 are not a double printing.

**Open**
- Hungaricana stopped by auto mode after 8 lookups (a script in the browser tab, five numbers at a time): user task 16.
- XI/417 in Porčić no. 74; Anjou-kori oklevéltár 1342–1350 not local; doubtful dates listed in the state file.
- Stage 3 (`volume-read`) next, in a fresh session. Nothing committed.


## 2026-12-22: Vol. XI Hungaricana lookups
**Done**
- The other 65 Vol. XI DL numbers looked up on Hungaricana at the user's request, one search page at a time in the
  browser (no script). All 73 are now done: 72 rows in `charter_images.csv` (53 charter, 15 source, 4 probable);
  XI/484 (DL 33740) not found. User task 16 closed.
- Every catalogue date compared with the stored date. Six catalogue dates are refuted by the dating clause (XI/50, 179,
  222, 326, 390, 406); the edition's dates stand.
- XI/253: the archive has 18 Nov 1356, the edition 17 Nov 1346, and both fit the clause. I tried the image but could
  not read the year for certain. Flagged `doubtful` in `date_checks.csv`.

**Decided**
- Numbers below 2000 are searched with `JELZ=(N)` (the »Reference code« field), because a plain number is read as a year.
- XI/409 (DL 35589) and XI/457 (DL 35963) carry misprinted DL numbers in the edition. They are linked to DL 33589 and 33963
  as `probable` (our inference: same suit and the same old signature, or the same report).

**Open**
- XI/253: the year, 1346 or 1356 (»Nicolaus quondam banus«, a sharper image).
- XI/484: no record of 1350 under DL 33740. Try the Hungaricana issuer or date search in stage 6.

## 2026-12-22: Vol. XI readings (stage 3)
**Done**
- Six reader agents (about 1.1M tokens) read 478 charters; one skipped two parts and was sent back. The nine Porčić
  2017 charters summarised by hand from his texts. 487 summaries, 92 with a doubt.
- Places: 1,000 mentions, 501 linked; 22 places added; 67 linked as doubtful by the spelling used in VIII–X (the link
  command overwrote the readers' notes; restored and joined). 440 of 487 places of writing mapped.
- 65 prices, 2 links, categories checked: 24 confirmations given the act underneath, 5 forms corrected.
- `classify.py`: archive and tradition rules widened for XI's source notes; in VIII–X only corrections followed
  (VIII/350, IX/108 Zagreb; VIII/439, X/337, 357, 369 from a register).
- Halász–Miljan 2014 edits XI/91; compared and cited. Build and `validate.py`: passed.

**Decided**
- A supplication's issuer is the petitioner (as the other XI supplications).
- A pledge turned into a sale counts as a price (XI/221); earlier purchases and pledges quoted do not (XI/50, 71, 194).
- Dubrovnik »Diversa notariae« are registers, like »Diversa cancellariae«.

**Open**
- See »3. Readings« in `docs/volumes/cdc_vol11_1342-1350.md`. Stage 4 (`volume-verify`) next, in a fresh session.
  Nothing committed.

## 2026-12-23: Vol. XI verification (stage 4)
**Done**
- Blind second reading of 50 Vol. XI charters by one fresh agent (about 136k tokens). Agreement between the two machine
  readings: date 48, issuer 47, action 40, form 48, tradition 48, archive 47 of 50; summaries 48 in substance.
- Every difference settled against the Latin and the source notes. Two rule faults fixed for all volumes (register
  copies at Dubrovnik; transcripts that survive only in a cartulary, 19 charters). Four acts, two summaries (both
  languages), two places corrected; XI/380 and 482 dates flagged doubtful. Build passed.

**Decided**
- A Dubrovnik register entry dated and placed by its registration is the commune's transcript (issuer Town or commune,
  form Transcript), as X/97; one the edition dates by the ruler's charter keeps the king as issuer (XI/282, 290, 292).
- Protests before a chapter or county court are »Dispute or settlement«.

**Open**
- XI/482 Christmas style; XI/380 year, »Curdig[ra]n«, »in Portis«. Stage 5 (`volume-publish`) next, in a fresh session.
  Nothing committed.


## 2026-12-23: Vol. XI publication (stage 5)
**Done**
- `build.py`: checks passed; the site now holds 1,910 charters (VIII–XI), 434 places, 12.0 MB.
- No web code or data shape changed, and every Vol. XI price unit already has its Croatian forms, so no browser check.

**Decided**
- Nothing new.

**Open**
- Commit when asked (Vol. XI stages 1–4 after fc7cf43, and this one). Stage 6 (`volume-search`) next, in a fresh session.

## 2026-12-23: Vol. XI literature search, batch 1 (stage 6)
**Done**
- The first batch of `searches.py next 20 --volume 11` (20 charters, plus XI/205 with 253) was searched on 14 sites and every result
  was logged. Google Scholar showed a robot check on the first query and was logged `blocked` for all of them.
- A new technique for the Hungaricana Library: search »Smič. XI. PAGE« (printed page = PDF page − 11), or the DL number written
  with a space (»Dl. 33 741«). It found the Anjou XXVII–XXXIV regest for nine batch charters.
- Read for the whole volume:
  - downloaded from Hrčak: Lupis–Shala 2023, Isailović 2016, Birin 2016, Isailović–Jakovljević 2012 (Brečevo), Laszlo Klemar 2016;
  - already local: Mirnik 2020, Strukić 2025, Brkanić 2026, Halász 2014, Pálosfalvi 2014 (174 only).
- Acta Albaniae I no. 70 (Google Books full view) dates XI/452 to March 1350.
- Dates:
  - 205 = 253, dated 17 Nov 1346 (double printing);
  - 138 → 19 Jan 1345;
  - 200 → 12 Oct 1345;
  - 253 confirmed;
  - 34 and 452 still doubtful, with fuller notes.
- `cites.py` now reads Mirnik's »11/1913: p, No. n« and Strukić's »Smičiklas 1913, p, br. n«.
- Build: checks passed.
- With the user's yes, three free Academia.edu downloads were saved to `sources/secondary/` and read:
  - Ternovácz 2025 (cited for XI/203);
  - Vojvodić–Pirivatrić 2023 (XI/134, 201–203);
  - Lala 2008 (no Vol. XI reference).
  Paid offers were declined, and the installer in the zip was neither opened nor kept.

**Decided**
- The CDC's 15 April for XI/452 is taken to come from Jireček's »ante 15 aprilis« (the project's reading). The stored date is not
  changed until it is settled.
- Mirnik's no. 94 is XI/125 (his CDC reference is a slip). Strukić's »1913 … br. 74« and »br. 78« are other volumes, so they are rejected.

**Open**
- Scholar for the 21 charters: retry first next session.
- `searches.py todo` 17, 19–21: downloads that need approval or must be saved by hand.
- Pálosfalvi's 26 page references to Vol. XI are not yet read.
- Reeve »Sergen« (CDC) or »Gergen« (Strukić) in XI/95.
- Brečevo and Bokoucha (Bukovica) are left for the gazetteer step.
- See docs/review.md, »Vol. XI literature search, batch 1«, and the volume file.

## 2026-12-23 (Vol. XI literature search, batch 2)
**Done**
- Anjou-kori oklevéltár XXIX (1345) saved from REAL-MTAK (user's yes for XXVI–XXXIV) to `sources/secondary/anjou29/` and read for
  the whole volume: 42 charters cited. Chrome blocked further automatic downloads; the rest went to `searches.py todo` 22.
- `anjou.py`: XXIX added; a page match whose date lies within 3 days is now »page+date«.
- Batch 2 (20 charters) searched on all 15 sites and logged; the Scholar searches for batch 1's 21 charters were retried after the
  user cleared the robot check (nothing new). `searches.py status --volume 11`: 41 charters done on all the sites asked for.
- Works read for the whole volume: Vručina 2023, Ternovácz 2019, Novak 2011, Pajur 2011, 2016 and 2024, Petrić 1996, Pavleš 2010;
  Anjou XXVI, XXVIII, XXX, XXXI, XXXIII and XXXIV read on the Hungaricana Library for the batch. 119 citation rows, 5 new works,
  8 Hungaricana links.
- Downloaded from Hrčak (approved): Pajur 2011 (hrcak112643), Pajur 2024 (hrcak468992), Regan 2020 (hrcak376092; no Vol. XI reference).
- Dates: XI/193 confirmed; XI/249 doubtful (the text gives 13 Oct); XI/216 note extended with Anjou XXX and the archive; XI/137
  carries a summary doubt (authenticity).
- Build: checks passed.

**Decided**
- The user's decision: the Internet Archive is searched only for doubtful (date or place of issue), papal and Dalmatian charters
  (24 finds in 515 searches, many of them the CDC's own sources; it is slow and ignores OR). `searches.py` asks for it only there
  (226 of 487 Vol. XI charters). Written into CLAUDE.md and the `volume-search` skill.
- Stipišić's 12 June for XI/204 and Novak's months for XI/115 and 473 are taken as slips (the project's conclusions).
- The user's decision: Anjou-kori oklevéltár XXXIV (1350) is not saved; it is read on the Hungaricana Library, like the other
  Anjou volumes not in `sources/`. Removed from `searches.py todo` 22.

**Open**
- `searches.py todo` 22–24 and the older 17, 20, 21.
- Halász 2009b (115 candidates), Škrinjar 2015 (41) and Pálosfalvi 2014 (26) to read for Vol. XI.
- XI/11 Hungaricana record; XI/249 Pécs transcript.
- See docs/review.md, »Vol. XI literature search, batch 2«.

## 2026-12-23 (Vol. XI: Anjou XXX and Piti's additions)

**Done**
- The user saved Anjou-kori oklevéltár XXX (1346, the whole volume, 712 pp.) and Piti's two articles of additions by hand;
  moved to `sources/secondary/anjou30/` and `piti2017/`. The 2022 article was already in `piti2022/` (saved 2026-12-21,
  never entered in `literature.csv`): the new copy went back to Downloads. Task 22 done.
- `anjou.py`: XXX added to FILES. `match --volume 11`: 93 leads for 44 charters, every one read; 37 new `anjou30`
  citations (XI/206–254); the rest were already cited or are neighbours on the same CDC page. Nine are Zadar notarial
  acts that Anjou registers only for their dating by King Louis. Every Smič. XI reference in the volume is now cited.
- Piti 2017 (papal letters of 1343, no CDC references): XI/126 (register entry, 12 Nov 1343, supports the project's
  correction from 1344) and XI/76 (the letter granting Bishop Jacob's petition for two notaries; the project's reading).
- Piti 2022: XI/255 is Anjou XXIX no. 888, printed under 1346; XI/197 is the same letter. Recorded as `same` in
  `charter_links.csv`; `anjou29` and `piti2022` cited for XI/255. Both articles added to `literature.csv`.
- Build: checks passed.

**Decided**
- The user's decision: Anjou XXXIV (1350) is not saved; it is read on the Hungaricana Library.

**Open**
- Anjou XXX gives DL/DF numbers for many of these charters (e.g. DL 3828, 33322, 35174, 33660, 35853, 66508, 66509;
  DF 256333, 256336, 230405, 282333, 255431, 219384): Hungaricana record links still to be looked up, a few at a time.
- I did not run `searches.py have` before asking for the 2022 article: run it before every request.

## 2026-12-23 (Vol. XI: Karbić, Jaklinović, Alduk, Isailović)

**Done**
- User tasks 17, 21, 23, 24 (user's approval of the downloads; Karbić saved by the user). Files in `sources/secondary/`:
  `karbic1999/` (scan, OCR'd), `jaklinovic2018/` (FFZG repository ODRAZ; Dabar showed a robot check and was not used),
  `alduk2022/` (dr.nsk.hr), `isailovic2019/` (Građa o prošlosti Bosne, doisrpska.nub.rs). All four in `literature.csv`.
- Karbić 1999: XI/486 (first known general congregation, Podbrižane in Luka). He dates it 1351; the text has MCCCL:
  `date_checks` doubtful, the edition's date kept. Podbursana = Podbrižane (his identification) not yet in the gazetteer.
- Jaklinović 2018 (the Vrbovec thesis; author not Dorić as the repository listing suggested): XI/86.
- Alduk 2022: XI/192 (Sinj and Cetina for Knin, November 1345).
- Isailović 2019: a new critical edition of XI/158 from the original DL 87181 (with the 1381 transcript DL 38486);
  also XI/157 and 192 cited.
- Acta Clementis VI (task 20): no free copy found online; still open.
- Build: checks passed.

**Open**
- XI/158: take Isailović's text into `editions.csv` and `edition_texts/` (stage-2 rule: a newer edition replaces the
  CDC text), and compare it with an OCR reading of its pages.
- Jaklinović 2018 also cites Vols VIII–X (VIII 396, 459–460, 521–522, 556, 572–574; IX 245, 311, 424; X 423–424);
  Alduk cites X 619–620; Isailović cites IX 101–102 (no. 87, a doubtful note dated 1322). Read and cite them in the
  next `cites.py --cited` pass.
- Gazetteer: Podbursana (XI/486) = Podbrižane, county of Luka (Karbić).
- Hungaricana links: DL 87181 and 38486 (XI/158).

## 2026-12-23 — Vol. XI literature search, batch 3; topical searches
**Done**
- Batch 3 of Vol. XI (20 charters) searched on all sites. 94 citation rows and 9 works added. Works read for the whole volume:
  Kekez 2011 (22 charters), Karbić 2000 (16), Ivšić 2014 (10), Antoljak 1962, Szeberényi 2012, Begonja 2017, Pisk 2011/2011b,
  Sekulić 1990, Dujmović 2018b/2019, Majnarić 2007; Klaić 1897, Pesty 1880 and Šišić 1914 read online.
- Hrčak downloads: Jakšić 1998, Antoljak 1962, Majnarić 2007, Bećir 2022, Gulin 2014.
- A background agent researched Lučić's manuscript (vol. 536) for XI/336: artifact »Lučić's manuscript and the date of Mladen III's
  death« (https://claude.ai/artifact/6djjppanYT6iL5xYc6fQFp). The note is printed out of order (between 26 April and 12 May):
  probably 1 May 1348. date_checks updated; todo 25 to check the manuscript.
- A second agent counted the charters without literature (report in the session scratchpad, not kept): in Vol. X 63 searched
  charters are mentioned nowhere, most of them coastal (Zadar private acts, Dubrovnik–Serbia, Naples registers).
**Decided**
- User: add four topical searches to the literature search (`serbian`, `bosnian`, `zadar`, `naples`), each only for the charters it
  fits (`searches.py selective`); documented in CLAUDE.md and the `volume-search` skill.
**Open**
- Blocked: Scholar (all 20), Hungaricana archives and Library (504), Internet Archive for XI/116.
- Topical searches for Vol. X and Vol. XI batches 1–2; the Serbian and Zadar leads named in the skill.
- User approved both downloads: Numizmatikai Közlöny 54–55 downloaded, Horváth–Huszár 1956 cited for XI/125 (10 works now);
  Karbić's thesis on Zagreb county stopped at dr.nsk.hr's robot check: `searches.py todo` 26.
- X/260: logged as found (Marasović-Alujević 2022, Ostojić II 402) but no literature row.
- Gazetteer: Podbrižane (XI/486), Kukljica for Cucliça (XI/183).

## 2026-12-23 — Vol. XI literature search, batch 4
**Done**
- Batch 4 of Vol. XI (20 charters, `next 20 --fresh`) searched and logged on every site (77 log lines). About 88 citation rows.
- Heller's gazetteers (heller1980, heller1980b, heller1978) cited for the whole volume, about 49 rows, each attestation's year and
  name form matched to the charter text; four page or year slips noted.
- Anjou XXXI and XXXIII regests read on the Hungaricana Library for 275, 288, 289, 295, 296, 305, 326, 381, 401, 406; Anjou LIII
  (Piti 2024) for 406. Other works read: Lučić 1974 (8 Lastovo charters), Ivančan 1904 (003, 170, 243, 340), Tkalčić 1886 (268,
  via MDZ), Pesty 1880 (326, via MDZ), Dujmović 2019 (386), Jireček 1904 (355, Internet Archive).
- Hrčak downloads (allowed): Vručina 2021, Ladić 2011, Dujmović 2016, Pofuk 2026, Sekulić 1989 (`sources/secondary/<key>/`).
- 5 Hungaricana links (252, 275, 289, 296, 305).
- Dates: XI/406 doubtful (Anjou LIII: 22 May 1369, Smič. XIV 183–184); XI/326 doubtful (3 or 4 December, how the 22nd day before
  Christmas is counted); XI/268 confirmed (13 March; Tkalčić gives the feast day).
- `cites.py`: PREFIX also reads Heller's »Cod. XI, 352« and Lučić's »SCD XI, 21«.
- Build: checks passed.
**Decided**
- With Google, Scholar and Bing all showing robot checks, the Google-based sites (books, fullview, scholar, ceeol, researchgate,
  repositories, zadar, serbian) are logged `blocked` for the batch and left for a retry; DuckDuckGo ignores site: with OR.
- Academia.edu downloads were not asked for this session; they are in `searches.py todo` 27.
**Open**
- Retry the blocked sites (`searches.py blocked --volume 11`, todo 28).
- Unread leads and doubts in docs/review.md, »Vol. XI literature search, batch 4« (Tkalčić 1886 in full, Thallóczy's Jajca,
  Halász 2025, Pisk 2015, Andrić 2008, Mályusz LK 1925 and 1930).
- Gazetteer: Napergoue Potpogagnichelmes (XI/317) = Na Prgovu pod poganji hom, Lastovo (Lučić).

## 2026-12-23 — Vol. XI, the three Academia.edu downloads (todo 27)
**Done**
- Downloaded from the user's Academia.edu account (free tier; the $1 »PDF Pack« offer declined each time; plain PDFs, no zip):
  Anjou-kori oklevéltár XXXIII (1349) (`anjou33`), Karbić–Miljan 2012, »Knezovi Zrinski u 14. i 15. stoljeću« (`karbic2012`, new),
  Dočkal 1952, »Povijest pavlinskog samostana svetoga Benedikta u Bakvi«, printed in Begović 2020 (`dockal1952`, new).
- `anjou.py` reads Anjou XXXIII (FILES); 37 leads, 31 »cited«: 27 Vol. XI charters newly cited from anjou33 (385–425), each
  regest's dates checked against the CDC (all agree; 422's day was already fixed in the overrides).
- Karbić–Miljan: XI/288, 289, 313, 380. Dočkal: XI/381 and the three inserts IX/326, 336, 381.
- `searches.py todo done 27`. Build: checks passed.
**Decided**
- The Google, Scholar etc. retry for batch 4 (todo 28) is its own job: the user cleared Scholar's robot check and Google works again,
  so it runs next, in a fresh session.
**Open**
- Retry the blocked sites: `searches.py blocked --volume 11` (Scholar 40, books/fullview/ceeol/researchgate/repositories 20 each,
  Hungaricana 16, Library 13, serbian 3, archive 1, zadar 1).


## 2026-12-24 — Vol. XI: retry of the blocked sites (Books) and the citation-form test
**Done**
- Google works again. Google Books searched for batch 4's 20 charters by name (Latin and Croatian forms); `books` logged for all 20.
  Klaić, Povjest Hrvata (1900), 103 read and cited for XI/288 and 289.
- User's test: search the CDC citation form (»CD XI, page« or »CD XI, number«) on Scholar, Google Books, Hrčak and Academia.edu for the
  same 20 charters. Every hit was checked against the charter's content before it was cited (user's instruction). 7 citations:
  Gajer 1978 (268, via Scep), Balog 2005 (251, ialsowcz), Pernjak–Smiljanić 2017 (381, cited by number), Ostojić 1987 (269),
  Ivšić 2015 (406, the Una boundary), Stipišić–Šamšalović 1959 (252, 305). 8 hits rejected after reading (page/number mix-ups,
  the neighbouring charter on the same page), and about 15 leads seen only in snippets (docs/review.md).
- Hrčak PDFs saved (allowed): gajer1978, balog2005, pernjak2017, ostojic1987, ivsic2015, senoa1949, kampus1993, adamcek1977.
  Two scans (Gajer, Šenoa) read with Tesseract.
- 6 works added to literature.csv (gajer1978, balog2005, pernjak2017, ostojic1987, ivsic2015, klaic1900). A duplicate key for
  Stipišić–Šamšalović was added and removed: the work was already `stipisic_samsalovic1959` (`have` with other words missed it).
**Decided**
- The citation form is worth a search step: 5 of the 7 citations were found by no name search. But most hits are noise or another
  charter: a CDC page holds the end of one charter and the start of the next, many authors cite by number, and »CD« is also Fejér,
  the Damascus Document and others. So every hit is read and matched to the charter's content (names, places, date) before it is
  cited. Whether it becomes part of the skill is the user's decision, after this sample.
**Open**
- The retry of the other blocked sites was not done (scholar names, fullview, ceeol, researchgate, repositories, Hungaricana,
  Library, serbian, zadar, archive): `searches.py blocked --volume 11`.
- Stipišić–Šamšalović 1959: 67 Vol. XI charters in the inventory, 3 cited (`cites.py --volume 11 --in stipisic_samsalovic1959`).
- By-products to cite: 0266 (Ostojić, Šenoa), 0405 (Kampuš, Adamček). Downloads that need approval: Buturac 1984 (dizbi.hazu.hr),
  Belaj, Benyovsky Latin 2013, Petrović 2021 (Academia.edu).

## 2026-12-24 — Vol. XI: the four downloads from the citation-form test
**Done**
- User allowed dizbi.hazu.hr (saved in memory) and approved the Academia.edu downloads. Downloaded: Buturac 1984 (dizbi, scan,
  OCR'd), Belaj, Templari i ivanovci na zemlji svetoga Martina, Benyovsky Latin 2013, Petrović 2021 (Academia.edu, free tier,
  the $1 PDF Pack declined each time, plain PDFs).
- Cited after reading: Buturac for XI/3 (churches of Stubica, Bistra, Stenjevec) and XI/268 (Šćitarjevo); Belaj for XI/268 (the
  lepers' ford); Benyovsky Latin for XI/336 (Mladen's illness and the plague); Petrović for XI/269–270. 3 works added.
- Rejected: Petrović's »CDC XI, 352-3, 1356« is CDC XII.
**Open**
- Buturac 1984: about 15 more Vol. XI references to read (docs/review.md). Belaj, 131: XI/429.

## 2026-12-24 — The citation-form search becomes a step; the prominent scholars
**Done**
- `searches.py`: new site `citeform` (the CDC citation form »CD XI, 352« by page or by charter number). `next` and
  `blocked citeform` print its queries: Scholar per charter (split at 7 phrases, Scholar cuts long queries), Google Books, Hrčak
  and Academia.edu several charters per query, with a warning for pages below 20. Logged for the 20 test charters.
- `volume-search` skill and CLAUDE.md: the step and its reading rule (page/number, two charters on one page, wrong volume,
  Fejér's and other »CD«), and a paragraph on prominent scholars' books.
- Count asked for by the user: the project cites almost none of the leading historians. N. Klaić only Izvori (1972) and 4 works
  by V. Klaić; Ančić 1 article (1 row); Margetić 1 article (1 row); Budak, Foretić, Raukar, Kurelac, Gruber nothing. Local PDFs
  never read for Vols VIII–XI (`cites.py` candidates, not checked): N. Klaić, Srednjovjekovna Bosna 98 (VIII 50, IX 39, X 6,
  XI 3); Margetić (3 PDFs) 45 (VIII 12, IX 8, X 25); Ančić 2013 6. Klaić 1967 and the Klaić 1972 TIFs have no text layer.
- `searches.py todo` 29: ten books by N. Klaić, Budak–Raukar, Raukar, Foretić and Ančić to get.
**Decided**
- User: the citation-form search is a step for every charter, with every hit read and matched to the content before citing.
**Open**
- `citeform` is now asked for every charter, also those searched before: `status` shows 0 of Vol. XI's 487 charters complete
  (20 have it). The older volumes (VIII–X) need it too.
- Read the local books for Vols VIII–XI: Srednjovjekovna Bosna, Margetić, Ančić 2013 (one job a session); OCR Klaić 1967.

## 2026-12-24 — Obsidio Iadrensis and Klaić 1975 read
**Done**
- The user supplied *Obsidio Iadrensis / Opsada Zadra* (MSHSM 54, 2007; PDF with a broken text layer, OCR'd, 354 pages) and an
  EPUB of N. Klaić, *Povijest Hrvata u ranom srednjem vijeku* (1975; converted to PDF for `cites.py`). Stored in
  `sources/secondary/obsidio2007/` and `klaic1975/`.
- Obsidio: 83 `cites.py` candidates, 56 cited after matching person, office and date to each charter (IX 1, X 22, XI 33);
  the rest are Ljubić references, a date misread as a number, or the neighbouring charter on the same page. Klaić 1975: 2 cited.
**Open**
- *Povijest Hrvata u razvijenom srednjem vijeku* (1976) is still wanted (todo 29): the EPUB was the early-medieval volume.
- `cites.py`: page lists (»str. 21, str. 23«) give only the first page. Doubts on XI/149, 167, 247 in docs/review.md.

## 2026-12-24 — cites.py: page lists, ibid pages, CDS/DZ; Majnarić 2021
**Done**
- `cites.py`: a page reference followed by more pages (»str. 21, str. 23«, »str. 64, 122, 123«, »str. 252, 588, 611«) now reads
  every page (`PAGE_MORE`, shared `bare_page`); a list item that starts a date (»dok. 54, 6. 6. 1333«) is skipped; an »Isto, dok. N,
  str. P« whose page does not fit no. N is marked »probably another work« (Obsidio's Ljubić references); the forms CDS, CDCDS and
  DZ are recognised. Check: `--volume 8 9 10 11 --cited` gives 1,841 lines against 1,707 with the committed version; no hit lost
  (the »only old« lines are the same charters with more PDF pages). The new hits are candidates, not read.
- Majnarić 2021 (supplied by the user) stored and added to literature.csv: nothing for Vols VIII–XI.
**Open**
- Read the new `--cited` candidates (about 130 lines, mostly Vols VIII–IX) as one job.

## 2026-12-24 — Srednjovjekovna Bosna and the cites.py candidates read
**Done**
- N. Klaić, *Srednjovjekovna Bosna* (Zagreb: Eminex, 1994), local PDF moved to `sources/secondary/klaic1994/`, added to
  literature.csv as `klaic1994`: 51 citations (VIII 25, IX 16, X 7, XI 3), each matched to the charter; her volume slips
  (»CD IX« for VIII, X and XI charters) resolved by content.
- The new candidates of the fixed `cites.py --cited` sweep read: 44 cited (Kampuš 1993 28, all his Vol. XI ones new; Ostojić 1987
  5; Lučić 1974 4; Antoljak 1962 3; Hunyadi 2010, Lučić 1969, Novak 1954, Matijević 2008 1 each). Rejections and doubts in
  docs/review.md.
**Open**
- Unresolved references (Antoljak X 122, Lučić 1974 XI 459, Ostojić X 79/81, 333/761, XI 731; Klaić n. 69) in docs/review.md.
- Still to read for Vols VIII–XI: Margetić and Ančić 2013 (as one job each); OCR Klaić 1967.

## 2026-12-24 — New order: all CDC volumes first, then the literature search
**Decided**
- User: download and process every CDC volume (I–XVIII, Supplementa I–II) through stages 1–5 before any more literature search.
  Written into CLAUDE.md, `new-volume` and `volume-search`.
- User: the InC volumes' full texts are shown on the site as for the others, credited to the edition (CLAUDE.md, architecture.md).
**Done**
- HAZU DiZbi checked (collection id 196996): 18 volumes and Supplementa I (1020–1270) and II (1271–1309). Licence marks: PDM
  (public domain) for Vols II–XV; InC (in copyright) for Vol. I (1967), XVI–XVIII and both Supplementa. The 15 missing PDFs
  were downloaded into `sources/primary/` (Vol. I is already local, as a rar). DiZbi's `?pr=v.pdf` address returns a viewer
  page; the PDF itself is the iframe's `src` (`/d17b118n/main/…pdf`). All 15 checked: real PDFs (440–828 pages, 32–64 MB),
  each with a text layer, title pages matching the file names.
**Open**
- The splitter handles the Smičiklas layout (Vols II–XV); Vol. I, XVI–XVIII and the Supplementa need a survey first.

## 2026-12-24 — Vol. XII, stage 1 (text), first part
**Done**
- Survey (stage 0) and split: 499 charters, nos. 1–499, in step with the Summarium. Splitter changes for XII (VIII–XI
  re-split byte for byte identical): small charter numbers taken in sequence, Summarium from 15 pt, `LOST_HEADINGS` (102),
  footnotes of lost-number parts follow their page, and footnotes only as the run of small lines ending a page (relative
  size, at most 9.5 pt; sheet marks, sheet numbers and specks do not break the run). The last change put back text lines
  that italic remarks had sent to the footnotes, and took the sheet marks out of the texts.
- OCR corrections, word flags and the OCR check (7.8% of words disputed; see the volume file). 125 field moves, 92 readings
  on the scan, 5 date lines dated by hand, 12 Cyrillic charters listed. `text_checks.py`: notes, apparatus, open brackets,
  lower-case notes all 0.
**Decided**
- The 19 Q-for-Ç words are recorded only after each is read on the page: they go with the scan sheets.
**Open**
- Stage 1 check 5 (scan sheets, about 14,300 strong flags, about 16 agents), then checks 6–7. Items in docs/review.md.

## 2026-12-24 — Vol. XII, stage 1 finished (scan sheets, checks 6–7)
**Done**
- Scan sheets: 147 sheets, 9,506 words, ten reader agents (about 0.95M tokens): 3,372 changed, 6,119 right, 15 unreadable;
  a second round of 12 sheets (622 words, two agents) after `scan_check.py` learnt to search further pages and to join words
  divided over a page break. Strong flags of Vol. XII 14,314 -> 4,534 (4,426 in the 12 Cyrillic charters).
- `scan_check.py`: the charters in `non_latin.csv` are left out of the text and footnote sheets (their Cyrillic was read as
  Latin letters, so flag_uncertain did not mark it).
- Fixed after recording: half-words to »?«, six doubled words, 15 move phrases; 73, 391, 465 notes moved; 36 parser flags closed.
- 82 dating clauses the program cannot read: 70 read by an agent, 12 Cyrillic not readable (`dates_read.csv`).
**Decided**
- 125 kept at 25 May (the clause names Boniface the pope); the conflict with no. 130's summary goes to stage 2.
**Open**
- Stage 2 (dates) for Vol. XII: start with `/clear`, then `/new-volume cdc_vol12_1351-1359.pdf`. Items in docs/review.md.


## 2026-12-24 — Vol. XII, stage 2 (dates and apparatus)
**Done**
- `check_dates.py`: popes Innocent VI to Martin V, three more feast forms. `differs` 72 -> 22, all settled: 18 corrected (three
  letters of Innocent VI a year or two off: 55, 63, 93; 61 by *exeunte*; 131 Epiphany, not June; 429 »31 April«), 27 confirmed,
  7 doubtful. 26 overrides.
- 90 links (inside XII and back to VIII–XI), every reference from VIII–XI into 1351–1359 matched; cited dates that differ noted.
- Hungaricana: 89 DL numbers looked up by an agent in its own tab, one search page at a time, no block: 88 rows; two misprinted
  DL numbers (38, 246), one not found (279).
- Newer editions: Porčić 2017 for seven Cyrillic charters (agent; texts checked against the page images), Halász–Miljan 2014 for
  235. `porcic.py` lists citations without a comma (XI/417 found) and knows two more glyphs.
- Agents: two (Hungaricana about 0.21M tokens, Porčić about 0.22M).
**Decided**
- Doubtful dates stay as the edition has them (257, 283, 327, 494, 495); 240 stored January 1356 with the 1357 case noted;
  245 and 287 dated after Porčić (1 January 1356, January 1357).
- Weekdays for feria dates are Julian: `check_dates.weekday()`, not Python's calendar (an early slip of mine, caught).
**Open**
- Stage 3 (`volume-read`) for Vol. XII: start with `/clear`, then `/new-volume cdc_vol12_1351-1359.pdf`. Open items in the volume
  file and docs/review.md. Nothing committed.

## 2026-12-24 — Vol. XII, stage 3 (readings)
**Done**
- Seven `charter-reader` agents (about 1.32M tokens) read 491 charters; batch 02 skipped parts d–f at first and was sent back.
  The eight newer-edition charters (Porčić: 59, 209, 240, 245, 287, 303, 304; Halász–Miljan: 235) summarised by hand.
- 499 summaries (103 with a doubt), 1,048 place mentions (455 linked), 54 prices, places of writing 435/441 mapped, 13 places added.
- `classify.py` widened for XII's source notes (Dubrovnik Lettere e commissioni, Innocent VI's registers, Libri di Spalato and
  others); outside XII only 08-0388 and 11-0367 changed, both checked; 09-0105 kept as Original.
- 23 forms and 6 issuers set by hand where the rule's guess and our summary disagreed.
**Decided**
- Cited documents from the reading give no new links: none of the dated ones is in the database. Outside acts are not added
  as link rows (as in XI).
- Supplications keep the petitioner as issuer (369, a cardinal), as in XI.
**Open**
- Stage 4 (`volume-verify`) for Vol. XII: start with `/clear`, then `/new-volume cdc_vol12_1351-1359.pdf`. 593 place mentions
  still unidentified; Klaić 1972 not compared. Nothing committed.

## 2026-12-24 — Vol. XII, stage 4 (verification)
**Done**
- Blind second reading of 50 charters (one fresh agent, about 141k tokens). Agreement between the two machine readings: date
  37 (8 without a year in the text), issuer 47, action 37, form 47, tradition 49, archive 48, prices 4/4, summaries 47.
- The action differences showed a volume-wide fault: 69 of 79 confirmations left at »Confirmation or transcript«; 41 set to
  the underlying act from our summaries. `volume-read` now asks for this check.
- `classify.py`: three source-note rules (transcribing chapter, Libri di Spalato, »Nalazi se u listini«); 12 charters change in
  VIII–XII, all checked.
- XII/32 to 1 October 1351 (sixth day of the Srijem congregation), place doubtful; 290, 482 confirmed; 443 flagged; 102 Križevci;
  summaries of 22, 165, 379 corrected in both languages.
**Decided**
- One-day differences from counting court terms (120, 206) stay as the edition has them; listed as judgement calls.
**Open**
- Stage 5 (`volume-publish`) for Vol. XII: start with `/clear`, then `/new-volume cdc_vol12_1351-1359.pdf`. Nothing committed.

## 2026-12-24 — Vol. XII, stage 5 (publication)
**Done**
- `build.py`: all checks passed; 2,409 charters on the site (499 of XII), 447 places, 378 links. Generated data checked: no
  replacement characters, every place has `name_hr`. No site code changed, so no browser pass.
**Decided**
- Nothing new; 495/409 stays in the double-printing list (495's year doubtful).
**Open**
- Vol. XII stages 1–5 done; stage 6 waits for every CDC volume. Next: Vol. XIII with `/clear`, then
  `/new-volume cdc_vol13_1360-1366.pdf` (survey first). Nothing committed.

## 2026-12-24 — Vol. XIII, survey and stage 1 (text)
**Done**
- Survey: Vol. XIII (1915, ed. Kostrenčić and Laszowski after Smičiklas; DiZbi 197009, PDM), same layout as VIII–XII, 425
  charters, Summarium, a new Index materiae and the index of names. Added to `VOLUMES`.
- Split: 425 charters, in step with the Summarium. The text layer gives footnotes the body's size (9.9 pt), so `01_split.py`
  now also starts footnotes at a footnote mark after a gap (`FOOTNOTE_MARKS_FROM = 13`); XII re-split byte for byte identical.
- 1,673 corrections proposed; 73 field moves; 8 dates read on the scan; 4 non-Latin charters listed. OCR check 5.0% disputed.
- Scan sheets: 114 sheets, 7,362 words, eight agents (about 0.85M tokens; five stopped by the usage limit and resumed):
  2,858 changed, 4,459 right, 27 unreadable; doubled halves fixed by hand. Strong flags 7,537 -> 356 (309 non-Latin).
- 92 dating clauses read by an agent (about 0.13M tokens): 4 differ from the edition (87, 160, 299, 300).
- Fixed: `check_dates.py` had no »sexagesimo« (176 false »differs«); `validate.py` did not find the Summarium in XI–XIII.
- `volume-text` skill: problems added by Vol. XIII.
**Decided**
- Hand readings that differ from the edition stay as `by_hand_differs` with the reason; the date is judged in stage 2.
**Open**
- Stage 2 (`volume-dates`) for Vol. XIII: start with `/clear`, then `/new-volume cdc_vol13_1360-1366.pdf`. Items in
  docs/review.md. Nothing committed.


## 2026-12-24 — Vol. XIII, stage 2 (dates and apparatus)
**Done**
- All 26 differing dates settled, plus the hand reader's doubts and the court-term dates (31 clauses counted by hand): 51 rows in
  `date_checks.csv` (7 corrected, 35 confirmed, 9 doubtful), 9 overrides. The edition miscounted three term days (101, 399, 419);
  376 is Visegrád, 8 April; 30 is the same charter as 333 (1365); 125 dated 23 Nov. 1361 after Popić–Bećir.
- Hungaricana: 87 DL numbers by an agent in its own tab, no block (about 0.15M tokens): 85 charter, 2 probable; three misprinted DLs.
- Newer editions by an agent (about 0.14M tokens): Porčić no. 90 (180), Popić–Bećir docs 57–58 (125, 130), Halász–Miljan no. 11 (145).
- 63 links; new `pipeline/links.py suggest` (cited dates in the apparatus matched to charters), noted in CLAUDE.md and the skill.
- `validate.py`: footnote Latin check skips charters with a newer edition.
**Decided**
- Undated letters whose addressee fixes a range are stored by the first year (299, 300: 1358), as for X/204.
- Day n of a court term = term day + n − 1 (as the edition counts in 362); written into `volume-dates`.
**Open**
- Stage 3 (`volume-read`) for Vol. XIII: start with `/clear`, then `/new-volume cdc_vol13_1360-1366.pdf`. Nine doubtful dates in
  docs/review.md. Nothing committed.

## 2026-12-24 — Vol. XIII, stage 3 (readings)
**Done**
- Six `charter-reader` agents (about 1.12M tokens) read 421 charters; 125, 130, 145, 180 by hand from the newer editions. 425 summaries,
  42 with a doubt; three of the readers' corrections of the editor checked on the Latin (212 Urban V, 237 Bari, 349 Molat).
- Places of writing: XIII's date lines put the Latin form in brackets after the place (»U Zadru. (Jadre)«) and give foreign places in the
  nominative; `02_build_db.py` reads both, 169 -> 381 of 425 mapped (XI/8 gained Zadar; nothing else changed in VIII–XII).
- 816 place mentions, 392 linked; 32 places added. `classify.py` widened (Commemoriali, chapter reports and letters, breviary); 13
  traditions changed in VIII–XII, all right.
- 49 prices, 3 links from cited documents, 19 underlying acts and 27 forms set for confirmations.
**Decided**
- A Latin gloss in brackets after the place of writing is dropped from the printed place; a bare bracketed name right after the date
  (»(Zadar)«) is the place itself.
- A sum quoted from an earlier charter we hold is not repeated in `prices.csv` (284 → XII/83).
**Open**
- Stage 4 (`volume-verify`) for Vol. XIII: start with `/clear`, then `/new-volume cdc_vol13_1360-1366.pdf`. About 340 place names
  unidentified. Nothing committed.

## 2026-12-24 — Vol. XIII, stage 4 (verification)
**Done**
- Blind second reading of 50 charters by one fresh agent (about 139k tokens); compared field by field and by eye.
- Rule faults fixed for every volume in `classify.py`: the »Other« archive rule beat Posedarje and Körmend after »grof.«; the Zagreb
  archdiocese, an OCR »«« before Zadar, »Liber reformationum«, »prepisao« and Lucius's »Notae« were missed. 35 values changed in
  VIII–XIII, each read.
- 254 corrected to 15 March 1364 (the edition's 5 March is a slip; scan); 154 flagged (Urban V's first year in April 1362); 132 had lost
  its year through an override row, restored, and `validate.py` now reports such rows.
- Summaries of 178, 281 and 422 corrected in both languages; doubt added to 132.
- `docs/second_reading.md`: Eisenstadt added to the archive list.
**Decided**
- Petitioners stay the issuer of papal supplications (as most in VIII–XIII); »Lucio Notae fol.« counts as a manuscript book.
**Open**
- Stage 5 (`volume-publish`) for Vol. XIII: start with `/clear`, then `/new-volume cdc_vol13_1360-1366.pdf`. 154's year and the measure
  »quinquade« (281) open. Nothing committed.

## 2026-12-24 — Vol. XIII, stage 5 (publication)
**Done**
- `build.py`: all checks passed; 2,834 charters in the site, all 425 of Vol. XIII; 444 charter links, none before its target. Problems
  list unchanged (XII/495–409). No web code or data shape changed, so no browser pass.
**Decided**
- Nothing new.
**Open**
- Next: Vol. XIV, stage 0 (`/clear`, then `/new-volume` with the Vol. XIV file). Stage 6 for XIII waits until all CDC volumes are
  through stage 5 (user, 2026-12-24). Nothing committed.

## 2026-12-24 — Audit of the project instructions
**Done**
- `CLAUDE.md`, the skills, `charter-reader` and the memory notes checked for outdated or contradicting instructions. Fixed: the second
  full reading for issuer and act in `volume-read` (`reading.py collect` does it), the old count of 15 search sites in `new-volume` and
  `volume-search` (`SITES` has 20, some only for certain charters).
**Decided**
- The separate check of confirmations and transcripts (Vol. XII) stays.
- Google robot check (user): continue on Bing or DuckDuckGo; with no find, Google and Scholar are logged `nothing`, Books, full view and an
  unfinished `citeform` `blocked`, to be retried. Written into `volume-search`.
**Open**
- `../populus-early-modern-croatia/` was not found (used by `gazetteer.py` and `volume-read`).
- Vol. XIV not started: `/clear`, then `/new-volume cdc_vol14_1367-1373.pdf` (survey first). Nothing committed.

## 2026-12-24 — Vol. XIV, stages 0 and 1 (survey and text)
**Done**
- Survey, split into 434 charters, OCR check, notes moved out of the texts, 7,936 doubtful words read on the scan (3,692 changed), 95 dating
  clauses judged by hand. Numbers and open points in `docs/volumes/cdc_vol14_1367-1373.md`.
- Faults found on the way and fixed for earlier volumes: a false »!« from the OCR correction rule (88 places in VIII–XIII, »predict!« for
  »predicti«); two lost first lines in XI (233, 234).
- `ocr_correct.py` and `flag_uncertain.py` run their two alignments side by side.
**Decided**
- The last charter keeps its printed number: `cdc-14-0435`; there is no 434 (user).
- The new splitter rules apply from XIV only. XI, XII and XIII were split again and came out unchanged; VIII–X were not run.
**Open**
- Stage 2 (`volume-dates`) for Vol. XIV: start with `/clear`, then `/new-volume cdc_vol14_1367-1373.pdf`. 22 differing dates and 157, 208, 258.
- The nine readers cost about 1.02M tokens and were started without giving the user the figure first, as had been promised.
- Nothing committed.

## 2026-12-24 — Vol. XIV, stage 2 (dates and apparatus)
**Done**
- All differing dates and court terms judged: 15 corrected (3, 218, 433 and 435 to another year; 435 is of 1273), 25 confirmed, 6 doubtful.
- 84 links; three letters printed twice. Eight newer texts (Popić–Bećir 2022, Halász–Miljan 2014), checked against an OCR of their pages.
- Hungaricana: 72 charters by one agent (about 0.16M tokens), no block; one misprinted DL (101).
- Build and checks run; stage 3's summaries are the only thing missing for XIV.
**Decided**
- King Louis I's regnal years count 1342 as year 1 (own finding, 26 of 28 charters); XIII/10 is confirmed as 1360. In `volume-dates`.
- 435 keeps its number in Vol. XIV and is stored under 1273.
**Open**
- Stage 3 (`volume-read`) for Vol. XIV: start with `/clear`, then `/new-volume cdc_vol14_1367-1373.pdf`. Six doubtful dates in docs/review.md.
  Nothing committed.

## 2026-12-24 — Vol. XIV, stage 3 (readings)
**Done**
- 426 charters read by six agents, 8 by hand from newer editions; summaries, places, categories, prices and links recorded. Numbers and open
  points in `docs/volumes/cdc_vol14_1367-1373.md`, doubts in `docs/review.md`.
- XI/406 redated to 22 May 1369: Vol. XIV prints the same act from the same original (no. 128).
- Build and checks run without the web part; nothing new on the problem list.
**Decided**
- Council notes printed by Lucius without a named issuer count as acts of the commune.
- A confirmation or transcript whose inserted charter we hold takes that charter's act, also when the text is not printed again.
**Open**
- Stage 4 (`volume-verify`) for Vol. XIV: start with `/clear`, then `/new-volume cdc_vol14_1367-1373.pdf`. About 380 place names
  unidentified. Nothing committed.

## 2026-12-24 — Vol. XIV, stage 4 (verification)
**Done**
- Blind second reading of 50 charters by one fresh agent (about 137k tokens); compared field by field and by eye. No date contradicted.
- Summaries of 102 and 422 corrected in both languages; acts of 206 and 429; a price (154) and a place (171) added.
- Source rules in `classify.py` widened for every volume: 34 traditions and 6 edition labels changed in VIII–XIV, each read.
- `build.py` and `validate.py` made faster (user's request): PDFs read in four processes, checks beside the web build, the second database
  build only when the date lists changed. Same checks, same results.
**Decided**
- Lucius's »Note chronologiche« count as a manuscript book, as »Notae Joannis Lucii« already did; the Florentine Capitoli as a register.
**Open**
- Stage 5 (`volume-publish`) for Vol. XIV: start with `/clear`, then `/new-volume cdc_vol14_1367-1373.pdf`. Nothing committed.

## 2026-12-24 — Vol. XIV, stage 5 (publication)
**Done**
- `build.py`: 3,268 charters in the site, all 434 of Vol. XIV; the problem list holds only XII/495–409, as before.
- Pages looked at in both languages, since XIV has the first undated charters (135–138) and one of 1273 (435); both show rightly.
- Older website faults found there and fixed: the map's note on charters outside the view showed another text (a string key given twice;
  the build now stops on that); an empty 1243 panel in Compare, from a charter printed twice; overlapping year labels in the chart.
- `validate.py` no longer lists the never printed XIV/434 as missing.
**Decided**
- Nothing new.
**Open**
- Next: Vol. XV, stage 0 (`/clear`, then `/new-volume` with the Vol. XV file). Stage 6 for XIV waits until all CDC volumes are through
  stage 5 (user, 2026-12-24). Nothing committed.

## 2026-12-24 — Vol. XV, stages 0 and 1 (survey and text)
**Done**
- Survey, split into 309 charters, OCR check, notes moved out of the texts, doubtful words read on the scan, 71 dating clauses judged by hand,
  the edition's errata entered. Numbers and open points in `docs/volumes/cdc_vol15_1374-1378.md`.
- Vol. XV is set in a new typeface that the PDF's text layer reads badly: its italics now come from Tesseract, its Latin is corrected from
  words attested in VIII–XIV. Words for the sheets: 4,639 (XIV: 7,936).
- VIII–XIV split again with the changed splitter: unchanged.
**Decided**
- The new splitter, correction and remark rules apply from XV only.
- All 72 sheets read by agents (user, after being told the cost: about 0.6M tokens, which is what it took).
- A misprint the edition itself corrects in its errata is replaced in the text and listed in the volume's file.
**Open**
- Stage 2: 17 dates that differ from their text; 165 and 167 are one charter printed twice (errata). Cyrillic of 17, 77, 116, 168.
- Nothing committed.

## 2026-12-24 — Vol. XV, stage 2 (dates and apparatus)
**Done**
- 24 dates judged (12 corrected, 10 confirmed, 2 doubtful); 183 moves to 1372, 181 from Avignon to Rome. 81 links. Three newer texts (Halász–Miljan 2014,
  Popić–Bećir 2022), checked against an OCR of their pages. Ten Roman numerals corrected on the scan.
- The build now reads five DL numbers it had missed (X/290; XV/104, 254, 261, 271).
- Hungaricana: 49 charters looked up, 49 records (48 charter, 1 source). The first try met a server outage, the second worked (one agent, about
  0.23M tokens in all). 3 and 244 were also read on the archive's photographs.
**Decided**
- Nothing new; 183's year is the project's own conclusion and is marked so.
**Open**
- 30 and 244 stay doubtful; the source notes of 12 and 199 disagree with the archive (`docs/review.md`).
- Next is stage 3 (`volume-read`): start with `/clear`, then `/new-volume cdc_vol15_1374-1378.pdf`. Nothing committed.

## 2026-12-25 — Vol. XV, stage 3 (readings)
**Done**
- 306 charters read by five agents (about 0.83M tokens), 3 by hand from newer editions; summaries, places, categories, prices and links recorded.
  Numbers and open points in `docs/volumes/cdc_vol15_1374-1378.md`, doubts in `docs/review.md`.
- Two wrong date-line corrections of stage 1 found and removed (21, 22). `classify.py` and `links.py` repaired.
- Build and checks run without the web part; nothing new on the problem list.
**Decided**
- Perpetual grants against a yearly rent count as a lease (196–198), as in XIII/27.
**Open**
- Stage 4 (`volume-verify`) for Vol. XV: start with `/clear`, then `/new-volume cdc_vol15_1374-1378.pdf`. Nothing committed.

## 2026-12-25 — Vol. XV, stage 4 (verification)
**Done**
- Blind second reading of 50 charters (one agent, about 0.14M tokens), compared and settled against the Latin; table and decisions in `docs/review.md`.
- Summaries of 120, 214, 217, 225, 287 and 289 corrected in both languages; issuer of 206, form of 217.
- `classify.py`: 4 traditions and 12 archives changed in X–XV, each read. Build and checks run without the web part.
**Decided**
- An act before a town court counts as the town's, like acts before a chapter (206).
**Open**
- Stage 5 (`volume-publish`) for Vol. XV: start with `/clear`, then `/new-volume cdc_vol15_1374-1378.pdf`. Nothing committed.

## 2026-12-25 — Vol. XV, stage 5 (publication)
**Done**
- `build.py`: 3,577 charters in the site, all 309 of Vol. XV; nothing new on the problem list. Pages looked at, no fault found; website code unchanged.
- README: Vol. XV added, counts of charters and newer editions corrected.
- Counted for the user, over VIII–XV: 142 of 3,577 dates corrected (54 of them in the year), 76 doubtful.
**Decided**
- Nothing new.
**Open**
- Next: Vol. XVI, stage 0 (`/clear`, then `/new-volume` with the Vol. XVI file). Stage 6 for XV waits until all CDC volumes are through
  stage 5. Nothing committed.

## 2026-12-25 — Vol. XVI, stages 0 and 1 (survey and text)
**Done**
- Survey, split into 430 charters, OCR check, notes moved out of the texts, 3,259 doubtful words read on the scan by four agents (about 0.64M tokens;
  0.4M had been announced), 108 dating clauses judged by hand, the edition's errata entered. Numbers and open points in `docs/volumes/cdc_vol16_1379-1385.md`.
- XVI (1976) has a new layout: rules of its own in the splitter; those made for XV now hold for XV only. VIII–XV split again: unchanged.
**Decided**
- Words joined or cleaned only on the two Tesseract readings are recorded as `two_readings`, not `checked_on_scan`.
**Open**
- Stage 2: 35 dates that differ from their text and six found by hand (24, 92, 165, 345, 351, 429).
- Stage 5: the site's rights line says »Public Domain Mark« for every volume; XVI is marked in copyright.
- Next: `/clear`, then `/new-volume cdc_vol16_1379-1385.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVI, stage 2 (dates and apparatus)
**Done**
- 49 dates judged (23 corrected, 19 confirmed, 7 doubtful), 113 links, 20 Hungaricana records (looked up in the browser, no agent). No charter is printed again in full in the
  local newer editions. Details in `docs/volumes/cdc_vol16_1379-1385.md`, doubts in `docs/review.md`.
- 360 first corrected to 18 July from the edition's text, then taken back: the archive's abstract of the original has 19 July.
- `02_build_db.py` finds DL numbers printed »nr.«. Build and checks run without the web part: only the missing summaries of XVI and the known XII/495–409.
**Decided**
- Where heading and text of the edition disagree on a numeral, look the charter up in the archive if it can be found there before correcting (added to the skill).
**Open**
- 143, 248, 348, 405 rest on the edition's text alone. Academy and Dubrovnik charters were not looked for in Hungaricana.
- Stage 3 (`volume-read`): start with `/clear`, then `/new-volume cdc_vol16_1379-1385.pdf`. Nothing committed.

## 2026-12-25 — AI models recorded in the README
**Done**
- README section »AI models used«; `pipeline/models_used.py` counts replies per model from the local session logs, keeps them in
  `data/manual/models_used.csv` and rewrites the README table. Rule added to `CLAUDE.md`.
**Decided**
- The README always says which models were and are used (user). The logs are followed, not the commit trailers, where the two disagree.
**Open**
- The logs begin on 8 December 2026: the work before that is known only from commit trailers.

## 2026-12-25 — Vol. XVI, stage 3 (readings)
**Done**
- 430 summaries in English and Croatian, 923 place mentions (578 linked), 57 sums, 4 links, categories. Six Sonnet 5.5 readers, about 1.12M tokens; 37 charters
  without a printed text by hand. Details in `docs/volumes/cdc_vol16_1379-1385.md`, doubts in `docs/review.md`.
- New `gazetteer.py links FILE`; source-note and form rules in `classify.py` widened. Build and checks without the web part: only the known XII/495–409 is left.
**Decided**
- A charter printed without its text is summarised from the editor's summary, and the doubt field says so.
- Charters without text are taken out of the readers' batches beforehand (scratch script; worth building into `reading.py prepare` for XVII).
**Open**
- 299 place names and five places of writing. The readers' disagreements with the editor in 168–240 were not all checked against the Latin: stage 4 should
  include 196, 232, 234 and 239.
- Stage 4 (`volume-verify`): start with `/clear`, then `/new-volume cdc_vol16_1379-1385.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVI, stage 4 (verification)
**Done**
- Blind second reading of 52 charters (one agent, about 0.17M tokens), compared and settled against the Latin; table and decisions in `docs/review.md`.
- 317 redated to 7 November 1383. Eleven summaries corrected in both languages, five of them wrong in content (56, 157, 158, 293, 309); »Sclavonia« of the Ancona books
  no longer given as Slavonia; act of 318, price of 196.
- `classify.py`: 13 values changed in XV and XVI, each read. `second_reading.py prepare --also`. Build and checks run without the web part: only the known XII/495–409.
**Decided**
- Charters printed without text are not drawn for the second reading. Points an earlier stage leaves to be checked are added with `--also`.
**Open**
- »Castle serfs« for *iobagiones castri* in all volumes: a wording to settle once for the whole site.
- Stage 5 (`volume-publish`): start with `/clear`, then `/new-volume cdc_vol16_1379-1385.pdf`. The rights line must be changed first. Nothing committed.

## 2026-12-25 — Vol. XVI, stage 5 (publication)
**Done**
- `build.py`: 4,007 charters in the site, all 430 of Vol. XVI; only the known XII/495–409 on the problem list. Pages looked at in the browser, no fault left.
- The rights line now follows the volume (XVI in copyright, VIII–XV public domain) and each charter page names the volume's editors.
- 39 charters of which the edition prints no text (37 in XVI, VIII/16, X/194) say so on their page; their flags are closed.
- README: Vol. XVI added, counts and rights corrected.
**Decided**
- Nothing new.
**Open**
- XVII, XVIII, I and the Supplementa need rights and editors in `VOLUMES` (`02_build_db.py`), now a line in the skill `volume-publish`.
- Next: Vol. XVII, stage 0 (`/clear`, then `/new-volume` with the Vol. XVII file). Stage 6 for XVI waits until all CDC volumes are through
  stage 5. Nothing committed.

## 2026-12-25 — Vol. XVII, stages 0 and 1 (survey, text)
**Done**
- 442 charters (1386–1394, edited by Gunjača and Stipišić, 1981) split; 2,678 doubtful words read on the scan, 56 dating clauses judged by hand, errata entered, endorsements and
  footnotes moved out of the texts. Rights, credit and editors of XVII set in `VOLUMES`. No strong flag is left on a word; details in `docs/volumes/cdc_vol17_1386-1394.md`.
- Build and checks run without the web part: the known XII/495–409, and the summaries of XVII, which come in stage 3.
**Decided**
- The main session reads the scan sheets itself instead of starting agents: 66 words are one image, the sheets are easy to read, and it costs far less than the 0.64M tokens of XVI.
**Open**
- For stage 2: 39 dates the program finds different, 43, 45 and 285 found by hand, and the years of 171, 180, 217, 303 and 311.
- Stage 2 (`volume-dates`): start with `/clear`, then `/new-volume cdc_vol17_1386-1394.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVII, stage 2 (dates and apparatus)
**Done**
- 37 dates judged (16 corrected, 14 confirmed, 7 doubtful), 78 links, 22 Hungaricana records (looked up in the browser, no agent). No charter was found printed again in
  the local newer editions. Details in `docs/volumes/cdc_vol17_1386-1394.md`, doubts in `docs/review.md`.
- The National Archives settle St Helen (22 May) and St Dominic (5 August), which move 6, 275 and 426; both are now in the skill `volume-dates`.
- Build and checks run without the web part: only the missing summaries of XVII and the known XII/495–409.
**Decided**
- Nothing new.
**Open**
- 43 and 45 rest on the edition's text alone. Academy and Dubrovnik charters were not looked for in Hungaricana.
- Stage 3 (`volume-read`): start with `/clear`, then `/new-volume cdc_vol17_1386-1394.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVII, stage 3 (readings); the Subsidia series
**Done**
- 442 summaries in two languages, 958 place mentions (556 linked), 50 places, 69 sums, categories. Details in `docs/volumes/cdc_vol17_1386-1394.md`, doubts in `docs/review.md`.
- The contents of all 16 Subsidia volumes were looked at: 1, 4 and 6 are directly useful, 5, 9–13 and 16 for office-holders. New: `itinerary.py`, `officeholders.py`.
- Vols. VIII–XVI checked for office-holders: 21 charters agree with the books and cite them, IX/435 stays doubtful with a better reason; some persons are not looked up yet.
- Build and checks run without the web part: only the known XII/495–409.
**Decided**
- Every volume, past and future, is checked against the Subsidia series (user).
**Open**
- The office-holders of VIII–XVI not looked up, listed in `docs/review.md`.
- Stage 4 (`volume-verify`): start with `/clear`, then `/new-volume cdc_vol17_1386-1394.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVII, stage 4 (verification)
**Done**
- Blind second reading of 50 charters (one agent, about 0.16M tokens), compared and settled against the Latin; table and decisions in `docs/review.md`.
- 15 summaries corrected in both languages, seven of the sample wrong in content (22, 97, 246, 254, 265, 290, 380); acts of 120 and 364; Siena identified in 178.
- `classify.py`: a charter printed from Smičiklas's modern copy counts under the archive of the original; five values changed, one in XVI, each read. Build and checks run
  without the web part: only the known XII/495–409.
**Decided**
- XVI/417 goes to the Begna archive like the others of its kind (replaces the decision of stage 4 of XVI).
**Open**
- Stage 5 (`volume-publish`): start with `/clear`, then `/new-volume cdc_vol17_1386-1394.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVII, stage 5 (publication)
**Done**
- `build.py`: 4,449 charters in the site, all 442 of Vol. XVII; only the known XII/495–409 on the problem list. README counts. No website code changed, so no look in the browser.
- 24 charters (14 in XVII, 4 in X, 2 in XV, 4 in XVI) showed a date doubt that was only the program's misreading; each recomputed and closed. Ten year flags settled earlier closed too.
**Decided**
- A date the program misreads gets a row in `dates_read.csv` (»agrees«, with the stored date as YYYY-MM-DD in the note); added to the skill `volume-dates`.
**Open**
- Next: Vol. XVIII, stage 0 (`/clear`, then `/new-volume` with the Vol. XVIII file). Stage 6 for XVII waits until all CDC volumes are through stage 5. Nothing committed.

## 2026-12-25 — Vol. XVIII, survey (stage 0) and text (stage 1)
**Done**
- 358 charters split, 1,766 doubtful words read on the scan by the main session, all source notes and printed summaries read through, 45 dating clauses judged by hand.
  Details in `docs/volumes/cdc_vol18_1395-1399.md`, doubts in `docs/review.md`.
- New script `join_spaced.py`; `check_dates.py` reads XC (only 17-0311 and 17-0379 change among the earlier volumes, their verdicts do not); `text_checks.py` finds more Croatian words,
  and with them five remarks in VIII, X and XII.
- Build and checks run without the web part: missing summaries of XVIII (stage 3) and the known XII/495–409.
**Decided**
- Nothing new.
**Open**
- Printed pp. 103–108 are missing from the DiZbi scan (73–76): on the user's list in `searches.py todo`.
- Remarks still inside the texts of 08-0136, 08-0161, 08-0442, 10-0291 and 12-0239: found, not moved.
- The new wording for charters on missing pages was not looked at in a browser: stage 5.
- Stage 2 (`volume-dates`): start with `/clear`, then `/new-volume cdc_vol18_1395-1399.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVIII, dates and apparatus (stage 2)
**Done**
- Dates, links, Hungaricana, itinerary, office-holders and newer editions; details in `docs/volumes/cdc_vol18_1395-1399.md`, doubts in `docs/review.md`.
- 40 and 173 are one privilege printed twice under two years; both moved to 24 August 1398 by the royal itinerary (project's own conclusion).
- Supplementa I–II searched for corrections of dates in earlier volumes: no list of them, eight leads for Vols. II, III, VI and VII, and one of them is probably wrong.
- Build and checks run without the web part: missing summaries of XVIII (stage 3) and the known XII/495–409.
**Decided**
- The Supplementa's datings are only leads: saved in `docs/review.md`, to be checked when each volume comes to stage 2 (user).
**Open**
- Stage 3 (`volume-read`): start with `/clear`, then `/new-volume cdc_vol18_1395-1399.pdf`. Places of issue to correct there: 185, 171, 66, 168, 169. Nothing committed.

## 2026-12-25 — Vol. XVIII, readings (stage 3)
**Done**
- 358 summaries (299 read by five agents, 59 from the editor's summary), corrected in both languages; places, acts, issuers, 34 sums and 25 links. Details in
  `docs/volumes/cdc_vol18_1395-1399.md`, doubts in `docs/review.md`.
- `reading.py` keeps charters printed without a text out of the batches.
- The populus place list was missing on this computer, so `gazetteer.py suggest` had silently left it out; fetched from GitHub into `sources/secondary/populus/` (local only).
- Build and checks run without the web part: only the known XII/495–409.
**Decided**
- Coordinates of Croatian places may be taken from github.com/tombali/populus-early-modern-croatia (user).
**Open**
- Volumes read while the populus list was missing may have names it could identify; from when it was missing is not known.
- Stage 4 (`volume-verify`): start with `/clear`, then `/new-volume cdc_vol18_1395-1399.pdf`. Nothing committed.

## 2026-12-25 — Vol. XVIII, stage 4 (verification)
**Done**
- Blind second reading of 64 charters (one agent, about 0.18M tokens), compared and settled against the Latin; table and decisions in `docs/review.md`.
- 17 summaries of XVIII corrected in both languages, and six in XI, XIII–XVI that also made a canon of a prebendary; five acts, three sources, four links.
- `classify.py` reads the misprint »Orginal«; only XVIII/45 and 51 change. Build and checks run without the web part: only the known XII/495–409.
**Decided**
- Nothing new.
**Open**
- Vice-bans as issuers are »Ban or magnate« in XI and XII, »County or court official« in XVI and XVIII, mixed in XVII: a rule to settle once for all volumes.
- Stage 5 (`volume-publish`): start with `/clear`, then `/new-volume cdc_vol18_1395-1399.pdf`. Rights and editors of XVIII must be in `VOLUMES`; the wording for charters on missing pages
  has not been seen in a browser. Nothing committed.

## 2026-12-25 — Vol. XVIII, stage 5 (publication)
**Done**
- `build.py`: 4,807 charters in the site, all 358 of Vol. XVIII; only the known XII/495–409 on the problem list. README counts.
- Six charter pages and the list looked at in the browser, among them the new wording for charters on missing pages. Two faults put right: 74–76 said their summary came
  from the charter's text, and notes ending in a full stop got a second one (all volumes).
- Stale flags of XVIII/83 (date read on the scan) and XVIII/73 (source note on the missing pages) closed.
**Decided**
- Nothing new.
**Open**
- Stages 1–5 are done for VIII–XVIII. Next by the order of 24 December: Vols. I–VII and Supplementa I–II, each from stage 0; stage 6 waits for them. Nothing committed.

## 2026-12-25 — Lessons of XVI–XVIII put into scripts and skills
**Done**
- Scripts stop or say so when a local source is missing. Found on the way: Engel's settlements had no coordinates in the database, because `engel.py` read a populus file that is not
  on this computer; it now reads the place list (591 of 4,431 located). Nothing on the site uses them.
- The build lists open flags the site cannot word and flags left open on what is settled. It found eight, all on date lines set by hand; closed. Tried on a copy of the database with two
  flags opened again: both are found.
- Skills `volume-verify`, `volume-publish`, `volume-read` and `new-volume` amended.
**Decided**
- The second reading also takes the riskier charters, and a few pages of every volume are looked at in the browser (user).
**Open**
- To settle for all volumes before I–VII are read: vice-bans as issuers, and »castle serfs« for *iobagiones castri*.
- About 970 charters of XVI–XVIII with a text had one reading only; a second one of all would cost about 2.7M tokens. Not decided.
- Names in earlier volumes that the populus list could identify were not looked for again. Nothing committed.

## 2026-12-25 — Vice-bans, castle warriors, second reading of the riskier charters
**Done**
- Vice-bans count as »Ban or magnate« in all volumes (rule in `classify.py`; 53 issuers changed).
- *Iobagiones castri* are »castle warriors« in 74 summaries of VIII–XVIII, and in the instructions for readers.
- Second reading of the 288 riskier charters of XVI–XVIII (six agents, about 1.09M tokens): 16 summaries corrected, nine of them wrong in fact; six labels. Figures and decisions in `docs/review.md`.
- `second_reading.py`: `--risky`, and `data/manual/second_readings.csv` keeps what has been read twice (454 charters of XVI–XVIII).
- Site rebuilt with all changes; only the known XII/495–409. Not looked at again in the browser: data changed, no website code.
**Decided** (user)
- Vice-bans are »Ban or magnate«; *iobagiones castri* are »castle warriors«; only the riskier charters get a second reading outside the samples.
**Open**
- The other charters of XVI–XVIII have had one reading only, by that decision. VIII–XV have had no reading of riskier charters.
- Who Bishop Henry of Wildenstein »Croatensis« was (XVI/83), and his see, is not looked up. Nothing committed.

## 2026-12-26 — Second reading of the riskier charters, Vols. VIII–XV
**Done**
- 1,170 charters read blind by 19 agents and compared with our readings (seven comparers, Vol. X in the main session); every fault settled by the Latin. About 5.0M tokens, more than the 3.5–4M announced.
- 100 summaries corrected, 64 of them wrong in fact; dates, places of issue, labels and eight sums. Lists and figures in `docs/review.md`.
- Followed up in all volumes: »in iudicio remanere«, »vterinus« (eight more summaries), dates counted from a term (one more, XII/120).
- Eleven Cyrillic letters of XIV–XV read on the scan, where the print is clear though the OCR is not.
- `classify.py` reads five more kinds of source note. Site rebuilt; only the known XII/495–409. Not looked at again in the browser: data changed, no website code.
**Decided**
- Nothing new by the user. Sorgues is a place of its own, no longer mapped on Avignon.
**Open**
- XII/46, 205, 219, 288 and 344 (Cyrillic) should be read on the scan too. Other Cyrillic charters outside the riskier group were not checked for this.
- The charters outside the samples and the riskier group have had one reading only, by the user's decision. Undecided points are in `docs/review.md`.
- Next by the standing order: Vols. I–VII and Supplementa I–II, from stage 0. Nothing committed.

## 2026-12-26 — Vol. VII, stages 0 and 1 (survey, text)
**Done**
- Survey: 376 charters, none skipped, no page missing. The splitter needed rules of its own, because the text layer gives half the pages smaller type; VIII–XVIII split again without any change.
- Text: summaries, source notes, footnotes and date lines read on the scan, about 1,950 doubtful words looked at, 289 transcribed. Details in `docs/volumes/cdc_vol07_1290-1300.md`.
- Found late: the text layer drops the rows of dots by which the edition marks gaps, so texts read as if whole. 138 put back in VII; new `print_checks.py` finds them.
- The same check on VIII–XVIII lists 1,526 such places in published texts (`docs/review.md`). Not looked at on the scan, nothing changed there.
- Build and checks run without the web part: Vol. VII has no summaries yet (stage 3); otherwise only the known XII/495–409.
**Decided**
- Nothing new by the user. Misprints of the edition stay as printed.
**Open**
- Whether and when to put the lost gaps back in VIII–XVIII, and to check their footnote marks: the user's decision.
- About 3,200 weakly flagged words of VII were not looked at; 20 dates and other points wait for stage 2.
- Stage 2 (`volume-dates`): start with `/clear`, then `/new-volume cdc_vol07_1290-1300.pdf`. Nothing committed.

## 2026-12-26 — Vol. VII: full texts for the charters from the Naples registers (user's request)
**Done**
- Makušev's book found online and read for all the notices: he too gives only Latin extracts in a Russian account, so the CDC's notices are his, put into Croatian. Rački likewise.
- Six cut texts replaced by full ones: 67, 126, 130, 271 (Wenzel 1874), 85 (*Registri* XXXIX, from a microfilm of the lost register), 347 (Minieri Riccio). Each compared with the page image and by program with the OCR.
- 126 redated from 1293 to 8 July 1294. Ten other dates flagged as doubtful. Double printings linked: 57/101, 82/122, 315/317, perhaps 46/138.
- The site's wording »newer edition« now says »newer or fuller«, because Wenzel is older than the CDC.
**Decided**
- 86 not replaced: the Italian edition has another version of the same day, not a better text of ours.
**Open**
- 30 notices have no full text anywhere looked at. What was not looked at: `docs/review.md`.

## 2026-12-26 — Vol. VII: the remaining Naples sources; Ricci 2017 (user's request)
**Done**
- Schipa's *Carlo Martello*, the *Syllabus* II/2 (1845, the CDC's »T. III«) and Óváry's list of copies looked at. No new full text: the 30 notices stay notices. Where copies may still be: `docs/review.md`.
- 332 and 344: issued at Barletta, not Naples. 82/122: Schipa's date, 23 June 1292, added to the date notes.
- The user gave Ricci 2017 (`sources/secondary/ricci2017/`). With it 107 and 108 redated from 1293 to 18 January 1278, and 187 from 1295 to 31 August 1280 (the same document as CDC VI/302).
**Decided**
- Nothing new by the user.
**Open**
- When Vol. VI is processed: link VI/302 with VII/187, and check its Wenzel charters for wrong indiction cycles.
- Ricci cites charters of other volumes too (II, III, V, VI, VIII); only what concerns the Naples charters of VII was recorded. Nothing committed.

## 2026-12-26 — Vol. VII: what the literature says of the grant to the Šubići of 1292 (user's request)
**Done**
- Found online and read on the grant: V. Klaić 1897, Antoljak 1972, N. Klaić 1974–75. N. Klaić 1976 (p. 417) and Hóman 1938 (p. 89) only in Google's snippets.
- Correction: the direct grant by Charles II is not unknown to the literature. V. Klaić translated it in 1897; later works use the confirmation (no. 86). None of those read says there are two. Details: `docs/review.md`.
- 144 (Andrew III, 1293): Antoljak holds it a forgery, N. Klaić uses it as genuine; recorded.
**Decided**
- Nothing new by the user.
**Open**
- Hóman 1938 and N. Klaić 1976 to be read in full (`searches.py todo`). Whether 144 gets an authenticity flag: stage 2. Nothing committed.

## 2026-12-26 — Vol. VII: the grants to Vladislav of 1292 (user's request)
**Done**
- Searched the database *Mezzogiorno medievale*: no new full text. The Accademia Pontaniana's database returned nothing; the printed *Registri* end with vol. L.
- Literature on the grants of 19 August 1292 to Vladislav; Brignoles as place of issue of 85 and 86. Details: `docs/review.md`.
- Dinić 1955 (Scribd) and Kiesewetter 1999 (Google Books snippets) checked: neither separates the two versions.
- Hóman 1936 and 1938, Ćorović, Kristó–Makk 1988 and Fostikov–Isailović 2018 checked online: none does either. Szűcs 1993 and Hardi 2007 not read (`searches.py todo`).
- Ćirković 1981, p. 450, read on the user's scan: grant by Andrew III, confirmed by Charles II; cites only Stanojević 1929 and 1934.
- Stanojević 1923 (Hrčak) and 1934 (Internet Archive) read: nothing on Slavonia, so no source for a grant by Andrew III. His *Kralj Dragutin* 1936 (Wikisource) has the title in 1291 from the Angevin side, no document named. Not read: Stanojević 1929.
**Decided**
- Nothing new by the user.
**Open**
- Kiesewetter 1999, pp. 370–382, to be read in full (`searches.py todo`). 233's place of issue: stage 2. Nothing committed.

## 2026-12-26 — Vol. VII: Angevin grants in the Registri, 1289–1295 (user's request)
**Done**
- 19 volumes of the *Registri* searched for grants to Hungarian, Croatian and Serbian recipients and for the eastern Adriatic; the texts of 19 August 1292 set side by side. Results: `docs/review.md`.
- 167 redated from 1294 to 1 September 1293; it is the same letter as 130 (linked).
- Correction: Fritz 2011 was never read (the saved file is a login page).
**Decided**
- Nothing new by the user.
**Open**
- Fritz 2011, Ančić (*Putanja klatna*, p. 84) and Nicolini's *Codice diplomatico* to be read before anything is called overlooked. Nothing committed.

## 2026-12-26 — Vol. VII: Fritz, Ančić, Nicolini; the Fascicoli (user's request)
**Done**
- Fritz 2011 (new CEU repository), Ančić 1997 (Academia.edu), Nicolini 1935 and 1955 (Polo Digitale Napoli) found, read on 1292–1299 and recorded for 64, 85, 86, 94, 167, 306, 308.
- 271 and 306 recognised as probably one charter; 306 flagged for its year.
- *I fascicoli della cancelleria angioina* I–III and Palmieri's inventory searched: nothing for the CDC, one lead (the queen's account of summer 1292). Results: `docs/review.md`.
**Decided**
- Nothing new by the user.
**Open**
- Stage 2: the year of 271/306. Not read: N. Klaić 1976 (349, 417), Kiesewetter 370–382, Szűcs, Hardi 2007. Nothing committed.

## 2026-12-26 — Vol. VII, stage 2: dates and apparatus
**Done**
- All 376 dates compared with their clauses; 18 corrected (3 of them flagged before), 13 more flagged as doubtful, 3 confirmed; the day of 13, 36, 215 and 286, lost by the splitter, put back. XVII/395 found to be VII/145 printed again and moved from 1393 to 1293.
- Links (also for older rows that cited 1290–1300), 47 prices, 54 Hungaricana records, the text of 104 from Popić and Bećir 2022, office-holders for 44, 45 and 250. Details: `docs/volumes/cdc_vol07_1290-1300.md`.
- Build and checks run; what they still list are open double datings and the missing summaries of VII (stage 3).
**Decided**
- Nothing new by the user.
**Open**
- `docs/review.md`, »Vol. VII, stage 2«: above all 10, 55, 78/119 and 371. Next: stage 3 (readings). Nothing committed.

## 2026-12-26 — Vol. VII, stage 3: readings
**Done**
- 376 charters read once: 369 by four agents (about 0.85M tokens; 0.75–0.9M announced), seven by the main session from newer or fuller editions. Summaries, places, issuers, acts, archives, places of writing.
- The readers' corrections of the editor compared with the Latin. Set right: *Barolum* is Barletta, not Bari; *paratinea* is a plot, not a boat shed; the kings of the redated Naples charters.
- The edition's »Cittavecchia« is Orvieto, »Aqui« Aix-en-Provence. 35 places added to the gazetteer.
- Build and checks run without the web part: no summary is missing; the double printings with two dates remain (XII/495–409 and three of VII).
**Decided**
- Nothing new by the user. English first names in VII as in Vols. X–XVIII, against the readers' instructions, until the user decides.
**Open**
- `docs/review.md`, »Vol. VII, stage 3«: above all the form of first names, and the date of 11.
- The Croatian summaries were not read through. Stage 4 (`volume-verify`) next: `/clear`, then `/new-volume cdc_vol07_1290-1300.pdf`. Nothing committed.

## 2026-12-27 — *Mezzogiorno medievale* searched for Croatia, Dalmatia and Slavonia
**Done**
- Database searched in Chrome by about 40 name forms (1,874 documents, about 550 passages looked at) and compared by word search with CDC II–VII and Supplementa I–II. All were already in `sources/primary/`; nothing had to be downloaded.
- About 25 leads not found there, listed in `docs/review.md`, »*Mezzogiorno medievale* against the CDC«. Nothing entered in the database.
- Checking again took one lead off (1335, »Elena banissa«: it is X/151).
**Decided**
- By the user: the check covers the CDC volumes of the 12th and 13th centuries and the Supplementa.
**Open**
- The leads against the other literature; the Ragusa and Cattaro hits; the 14th century. CDC IV/125 is of 1225, not 1241 (stage 2 of Vol. IV).
