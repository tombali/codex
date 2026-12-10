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

