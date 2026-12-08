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
