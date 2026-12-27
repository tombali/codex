# Changelog

Newest first.

## 2026-12-26
- Vol. VII, stage 3: 376 summaries in English and Croatian, 705 place names, issuers, acts and archives; 35 places added; papal letters dated »u Cittavecchii« placed at Orvieto; three links, one price.
- Vol. VII, stage 2: dates checked (corrections and doubts in `date_checks.csv`), links, 47 prices, 54 Hungaricana records; 104 has the text of Popić and Bećir 2022; Szőcs 2012 added to the literature.
- XVII/395 redated from 1393 to 1293 and linked with VII/145 (the same charter); 23 links of Vols. VIII–XVII now point to charters of VII.
- Vol. VII: Fritz 2011 and Ančić 1997 (*Putanja klatna*) on 64, 85, 86, 94, 167, 306, 308; Nicolini 1935 and 1955 added to the literature; 271 linked with 306 and the year of 306 flagged.
- Vol. VII: 167 redated to 1 September 1293 and linked with 130 (the same letter); Kekez 2011 and *Registri* XLVII added to 130, 159 and 167.
- Vol. VII: 85 and 86 placed at Brignoles (Provence); Krstić 2016, Dinić 1955, Kiesewetter 1999, Hóman, Ćorović, Ćirković 1981, Stanojević 1936 and Fostikov–Isailović 2018 on 85 and 86.
- Vol. VII: V. Klaić 1897, Antoljak 1972 and N. Klaić 1974–75 added to the literature of 86 and 144.
- Vol. VII: 107 and 108 redated to 1278, 187 to 1280 (Ricci 2017); 332 and 344 placed at Barletta; Schipa, *Syllabus* II/2, *Registri* XLIV/2 and Ricci added to the literature.
- Vol. VII: full texts from other editions for 67, 85, 126, 130, 271, 347; 126 redated to 1294; ten dates flagged; four double printings linked; 11 works added to the literature.
- Site wording: a text can come from a »newer or fuller« edition (EN, HR).
- Vol. VII: 376 charters added (`cdc-07-NNNN`), text cleaned: 3,720 word corrections, summaries, notes and footnotes read on the scan, 138 printed gaps put back. No summaries yet, not on the site.
- `01_split.py`: small print told relative to the body for VII; VIII–XVIII split again, unchanged. `02_build_db.py`: a transcribed footnote field keeps the editor's remarks taken out of the text.
- New `pipeline/print_checks.py`: lost rows of dots, footnote marks against footnotes, divided words.
- `check_dates.py`, `ocr_check.py`, `ocr_correct.py`, `flag_uncertain.py`, `validate.py`, `searches.py` know Vol. VII.
- Second reading of 1,170 riskier charters of VIII–XV: 100 summaries corrected (EN, HR), dates (among them IX/408 to 1300, XIII/285 to 1379), places of issue, labels, eight sums.
- »Vterinus« is a full brother: eight more summaries of XIII–XVIII. XII/120 is 13 May 1353.
- New places Sorgues, Óbuda, Daksa.
- `classify.py`: »Lib. stat.« is a manuscript book; Neapolitan »Arche«, Florentine »Missive«, »tabularium Zagrabiense« and »originalni notarski prijepis« are read.

## 2026-12-25
- Second reading of 288 riskier charters of XVI–XVIII: 16 summaries corrected (EN, HR), labels of XVI/168, XVII/147, XVIII/26 and 55; reference `depalma2013molfetta` (XVII/29).
- Vice-bans are »Ban or magnate« in all volumes (53 issuers); *iobagiones castri* are »castle warriors« (74 summaries, VIII–XVIII).
- `second_reading.py`: `--risky`, and a list of what was read twice (`data/manual/second_readings.csv`). `classify.py`: »splitska biskupija« is Split, »Donationes, fol.« a manuscript book.
- Missing local data is no longer passed over: `gazetteer.py suggest`, `pdfgrep.py`, `anjou.py`, `join_spaced.py` and the build stop, or the build lists it under PROBLEMS.
- `engel.py`: coordinates come from the populus place list; 591 of 4,431 Engel settlements have them again (none had, the file it read was missing).
- `validate.py`, `build.py`: list open flags without wording on the site and flags left open on what is settled; eight such flags on date lines closed (X/304, XI/418, XII/189, XV/17).
- Skills: lessons of XVI–XVIII (riskier charters in the second reading, a look in the browser for every volume, layout survey, two rules to settle).
- Vol. XVIII stage 5: in the site (4,807 charters); README counts; flags of XVIII/73 and XVIII/83 closed.
- Website: summaries of charters on missing pages say they come from the volume's list of charters (EN, HR); no double full stop after notes. `build.py`: seconds per step in `db/build.log`.
- Vol. XVIII stage 4: blind second reading of 64 charters; 17 summaries corrected (EN, HR), five acts, source of 150, Bács (pl-0026) in 57 and 58, 4 links.
- Six summaries of XI, XIII–XVI: the chapter's man is a prebendary, not a canon.
- `charter-reader`: told to keep canons and prebendaries, and feasts and their octaves, apart.
- `classify.py`: the misprint »Orginal« counts as an original (XVIII/45, XVIII/51).
- Vol. XVIII stage 3: 358 summaries (EN, HR), 964 place mentions (522 linked), places pl-1560 to pl-1625, 34 sums, 25 links, acts and issuers, 65 places of writing.
- `reading.py`: charters without a text are listed in `no_text.txt`, not given to readers. `gazetteer.py`: uses a local copy of the populus place list when that repo is not beside this one.
- Vol. XVIII stage 2: 9 dates corrected, 7 doubtful, 3 confirmed; 80 links between charters, 40 Hungaricana records, 7 references (`engeltoth2005`, `ctoth2013`, `stipisic1991`).
- `docs/review.md`: unchecked leads from Supplementa I–II on the dates of Vols. I–VII.
- Vol. XVIII stages 0 and 1: 358 charters split and corrected (56 printed without a text, 3 on pages missing from the scan), 17 passages moved, 12 date lines, 45 hand-read dates.
- `01_split.py`: rules for XVIII and lost pages (`LOST_PAGES`, flag `page_missing`); the site says when a text is on a missing page (EN, HR).
- `join_spaced.py`: joins letterspaced author names in source notes. `check_dates.py`: reads XC in years. `text_checks.py`: more words of the editor's remarks.
- Vol. XVII stage 5: in the site (4,449 charters); README counts.
- `check_dates.py`: a hand reading in `dates_read.csv` that agrees and names the stored date overrules a misread clause; 24 false date doubts (X, XV–XVII) and 10 settled year flags closed.
- Vol. XVII stage 4: blind second reading of 50 charters; 15 summaries corrected (EN, HR), acts of 120 and 364, archive of 151, Siena (pl-1559) in 178.
- `classify.py`: charters printed from Smičiklas's modern copies count under the archive of the original; 5 values changed (XVI/417 and four in XVII).
- Vols. VIII–XVI: office-holders compared with the Subsidia series; 22 references added (`ctoth2019esztergom`, `ctoth2019kalocsa`, `szocs2014`), date note of IX/435 extended.
- `officeholders.py`: charters naming provosts, canons and palatines the Subsidia books list. `itinerary.py`: royal itineraries 1382–1438.
- Vol. XVII stage 3: 442 summaries (EN, HR), 958 place mentions (556 linked), 50 places, 69 sums, 2 links, categories; dates of 276 and 414 corrected.
- `classify.py`: wording of Vol. XVII; of the earlier volumes only the archive of XVI/180 changes (unknown to Vienna).
- Vol. XVII stage 2: 37 date checks (16 dates corrected, 7 doubtful), 78 links, 22 Hungaricana records.
- Vol. XVII stage 1: 442 charters split; 2,865 words checked on the scan, 56 dating clauses read by hand, 10 date lines, 18 field moves, the apparatus of 266.
- `01_split.py`: rules for the layout of 1981 (source notes found by opening words or line pitch, errata leaf inside the volume); VIII–XVI unchanged. `VOLUMES`: XVII.
- Vol. XVI stage 5: site built, 430 charters added (4,007 in all); README counts and rights updated.
- Website: rights line per volume (XVI in copyright) with the volume's editors (new columns `credit_en`, `credit_hr` in `volume`); charters printed without text say so.
- `review_decisions.csv`: 38 »no text« flags closed (37 in XVI, X/194).
- Vol. XVI stage 4: blind second reading of 52 charters; date of 317 (7 Nov. 1383), 11 summaries, »Sclavonia« in 4, act of 318 and price of 196 corrected.
- `classify.py`: Ancona council books, the Begna archive, »Pergamene, svežanj«; 13 values changed in XV and XVI.
- `second_reading.py prepare`: `--also` adds charters; those printed without text are not drawn.
- Vol. XVI stage 3: 430 summaries (EN, HR), 923 place mentions (578 linked), 42 places, 60 places of writing, 57 sums, 4 links, categories.
- `gazetteer.py links FILE` links many names at once; a name standing twice in a charter is linked in both roles.
- `classify.py`: »Transumpt«, »Tr.«, modern »potvrđuje«, more archives and printed works; the form of 18 charters in X–XV and the tradition of XII/41 change.
- README: section »AI models used«; `pipeline/models_used.py` and `data/manual/models_used.csv` keep its table up to date from the session logs.
- Vol. XVI stage 2: 49 date checks (23 dates corrected, 7 doubtful), 113 links, 20 Hungaricana records, Halász–Miljan 2014 cited for 106.
- `02_build_db.py`: DL numbers printed »nr.« are found (XVI/100, DL 581).
- Vol. XVI stage 1: 430 charters split; 8,581 word corrections (3,475 checked on the scan), 15 date lines, 17 field moves, 108 dating clauses.
- `01_split.py`: layout rules for XVI on (`SET_OF_1976_FROM`); the 1934 rules hold for XV only, also in `ocr_check.py`, `flag_uncertain.py`, `scan_check.py`.
- `02_build_db.py`: Vol. XVI (rights InC), Croatian month names. `check_dates.py`: number words for 80 and 90.
- Vol. XV stage 5: site built, 309 charters added (3,577 in all); README counts updated.
- Vol. XV stage 4: blind second reading of 50 charters; summaries of 120, 214, 217, 225, 287, 289, issuer of 206 and form of 217 corrected.
- `classify.py`: modern copyists (»Prepisao D. Véghely«) are no longer old transcripts; more archive names; 16 values changed in X–XV.
- Vol. XV stage 3: 309 summaries, 648 place mentions, 27 places, 34 places of writing, issuer and act of every charter, 28 prices, 5 links.
- XV/21 and 22: a wrong scan correction of the date line removed (3 May, not 20 May).
- `classify.py`: more forms of »Izvornik«, »Iz izvornog …«, »Prepis«, Jugosl. akad., Zichy, Bartoli, Stojanović, Makušev; also changes 08-0453, 09-0041, 13-0002, 13-0414.
- `links.py`: output in UTF-8 (it stopped on Croatian letters).

## 2026-12-24
- Vol. XV stage 2: 24 date checks (12 dates corrected, 2 doubtful), 81 links, 3 newer texts (Halász–Miljan 2014, Popić–Bećir 2022), 10 numerals corrected, 49 Hungaricana records.
- `02_build_db.py`: DL numbers printed or read as »D. £.«, »D=L.«, »D. d.« are found (X/290; XV/104, 254, 261, 271).
- Vol. XV stage 1: split into 309 charters; 5,174 words checked on the scan (3,149 changed); 18 field moves; 27 date lines; 71 dating clauses judged by hand; 4 Cyrillic charters listed; the edition's errata entered.
- `02_build_db.py`: from Vol. XV »(Vidi listinu …)« and »(V. listinu …)« go to the footnotes like the editor's other remarks; VIII–XIV unchanged.
- `01_split.py`: from Vol. XV (new typeface) italic and date lines come from Tesseract, brackets, semicolons and raised numerals are restored; VIII–XIV unchanged.
- `ocr_correct.py`: rule `attested` from Vol. XV. `flag_uncertain.py`, `ocr_check.py`, `ocr_correct.py`: from Vol. XV aligned charter by charter (seconds instead of minutes). `scan_check.py`: also finds words that only Tesseract read.
- Vol. XIV stage 5: site built, 434 charters added (3,268 in all).
- Website: the map's note on charters outside the view was replaced by another text (key `outside` given twice, now `map_outside`); no empty year (1243) in map, charts and compare for a charter counted elsewhere; year labels no longer overlap.
- `build_web.py`: stops when an interface string is given twice. `validate.py`: a number the print passes over (XIV/434) is not reported as missing.
- Vol. XIV stage 4: blind second reading of 50 charters; summaries of 102 and 422 corrected, acts of 206 and 429, price added to 154, place to 171.
- `classify.py`: Lucius's »Note chronologiche«, Policorion leaves, Hevenesi's volumes, Florentine Capitoli, »Iz izvorne listine / originalne osude«, OCR »Far lati« (34 traditions, 6 edition labels in VIII–XIV).
- `build.py`, `validate.py`: faster (PDFs read in parallel, checks beside the web build, second database build only when the date lists changed); same checks.
- Vol. XIV stage 3: 434 summaries (108 with a doubt), 862 place mentions (412 linked), 32 places added, 40 prices, 13 links, 47 underlying acts set, 43 places of writing by hand.
- XI/406: dated 22 May 1369 (was 1349), the same original as XIV/128; the two are linked.
- `classify.py`: more spellings of archives (Zadar, Zagreb academy, Budapest museum, Vatican registers, Vienna, Begna; Florence, Ancona, Krk, Károlyi, Veszprém as Other) and traditions (28 values changed, 3 outside XIV).
- Vol. XIV stage 2: 46 date checks (15 dates corrected, 6 doubtful), 84 links, 72 Hungaricana rows, 8 newer texts (Popić–Bećir 2022, Halász–Miljan 2014).
- XIII/10: date 1360 confirmed (King Louis's chancery counted regnal years by calendar years); `volume-dates` skill: that rule, mid-Lent, double printings.
- `README.md`: Vols. X–XIV, newer editions used (65 charters), stages (Vol. XIV: text and dates) and current build commands.
- Vol. XIV stage 1: split into 434 charters (nos. 1–433, 435); 7,936 words read on the scan (3,692 changed); 117 field moves; 4 dates read on the scan; 95 dating clauses judged by hand (`dates_read.csv`); 11 Cyrillic charters listed.
- `01_split.py`: from Vol. XIV number and date lines read on the scan (`READ_LINES`), a printed gap in the numbers (`SKIPPED_NUMBERS`), and running heads told by their shape, not their height; XI–XIII unchanged.
- `ocr_correct.py`: a »!« that was a misread final »i« is dropped (88 places in VIII–XIII, 30 in XIV); two alignments in parallel, also in `flag_uncertain.py`.
- XI/233, 234: a lost first line of a page restored in each.
- `check_dates.py`: »septuagesimo« (70) added. `02_build_db.py`: Vol. XIV added to `VOLUMES`.
- `volume-search` skill: after a Google robot check go on with Bing or DuckDuckGo; Google Books and full view without a find are logged `blocked` and retried.
- Skills: `volume-read` no longer asks for a second full pass for issuer and act (`reading.py collect` records them); `new-volume` and `volume-search` point to `searches.py next` instead of a fixed count of sites.
- Vol. XIII stage 5: site built with all 425 charters (2,834 in all), checks passed.
- Vol. XIII stage 4: blind second reading of 50 charters; 254 dated 15 March 1364, 154 doubtful, 132's year restored; summaries of 178, 281, 422 corrected.
- `classify.py`: archives »grof. Begna/Batthyány«, »nadbiskupije zagrebačke«, »« Zadru«; traditions »Liber reformationum«, »prepisao«, »Lucio Notae« (35 changes in VIII–XIII).
- `validate.py`: reports date overrides with a year in the date line but none stored.
- Vol. XIII stage 3: 425 summaries (421 by six readers, 4 by hand from newer editions); 816 place mentions (392 linked), 32 places added; 49 prices; 3 links; categories set for confirmations and transcripts.
- `02_build_db.py`: places of writing read past a Latin gloss in brackets, in the nominative, after »Na« and after a footnote mark (XIII 381/425 mapped; XI/8 now Zadar).
- `classify.py`: traditions for Commemoriali copies, acts kept in a chapter's report, letter or notarial act, »Is kodeksa«, a breviary, Sladović (13 changes in VIII–XII).
- Vol. XIII stage 2: 51 date checks (7 corrected: 30, 101, 125, 303, 376, 399, 419; 9 doubtful), 9 overrides, 376 placed at Visegrád; 63 charter links; 87 Hungaricana rows; newer texts for 125, 130 (Popić–Bećir 2022), 145 (Halász–Miljan 2014), 180 (Porčić 2017).
- `pipeline/links.py suggest`: dates cited in a volume's apparatus, matched to charters. `validate.py`: footnote Latin check skips charters with a newer edition.
- Vol. XIII stage 1: split into 425 charters; 1,673 OCR corrections proposed and 7,317 words read on the scan (2,858 changed); 73 field moves; 8 dates read on the scan; 92 dating clauses read by hand (`dates_read.csv`); 4 non-Latin charters listed.
- `01_split.py`: from Vol. XIII a footnote also starts at a footnote mark after a gap (the text layer gives footnotes the body's size); VIII–XII unchanged.
- `check_dates.py`: »sexagesimo« (60) added; `validate.py` finds the misread Summarium headings of XI–XIII.
- `02_build_db.py`: Vol. XIII added to `VOLUMES`.
- Vol. XII stage 5: site rebuilt with 499 charters of Vol. XII (2,409 in all); all checks passed.
- Vol. XII stage 4: blind second reading of 50 charters; 41 confirmations and transcripts given their underlying act; XII/32 dated 1 October 1351 (place doubtful), date checks for 290, 482 (confirmed) and 443 (doubtful); XII/102 written at Križevci; summaries of 22, 165, 379 corrected, price note on 379.
- `classify.py`: a transcribing chapter of Zagreb is not the archive; »Libri di Spalato« and Split notarial books in the Zadar archive are Zadar; »Nalazi se u listini …« is a copy (12 charters in VIII–XII change).
- `volume-read` skill: check confirmations left without their underlying act.
- Vol. XII stage 3: 499 summaries (491 by seven reader agents, 8 by hand from Porčić 2017 and Halász–Miljan 2014), 1,048 place mentions (455 linked), 54 prices, 701 classification overrides (issuer, act, form), 35 places of writing in `issue_place_ids.csv`.
- Gazetteer: 13 places added (Voćin, Blagaj (Slunj), Karin, Skopje, Priština, Montefiascone, Cesena, Visoko, Bobovac, Brinje, Turda, Alba Iulia, Cazin); printed forms for Venice (»Mlecima« and OCR variants), Pécs, Avignon, Šibenik.
- `classify.py`: archive and tradition rules for Dubrovnik »Lettere e commissioni«, Innocent VI's »Beneficiorum collatio« / »Reg. stippl.«, Archivio di Stato in Venice, Križevci archives, »Libri di Spalato«, Bullettino, Zichy, Collectio Hevenessiana, Ruich, »Rukopis«, »Testamenta notariae«; changes 08-0388 and 11-0367 outside Vol. XII (09-0105 kept by an override).
- Vol. XII stage 2: 26 date overrides, 52 date checks (18 corrected, 27 confirmed, 7 doubtful), 90 charter links, 88 Hungaricana links (`charter_images.csv`), newer editions for 8 charters (Porčić 2017: 59, 209, 240, 245, 287, 303, 304; Halász–Miljan 2014: 235), XII/38 DL read 4229 on the page, XII/369 »VII.«.
- `check_dates.py`: popes Innocent VI to Martin V (regnal years from their coronations), »decolacionis«, »secundo die diei cinerum«, the Circumcision.
- `porcic.py`: CDC citations without a comma are listed (finds no. 74 = XI/417); glyphs 105 = ѕ, 106 = ѩ.
- Vol. XII: scan readings (3,403 words changed, 6,696 confirmed), 82 dating clauses read by hand (`dates_read.csv`), notes of 73, 391, 465 moved; stage 1 done.
- `scan_check.py`: skips the texts of charters in `non_latin.csv`; searches up to eight pages after a charter's first page; joins words divided over a page break.
- Vol. XII: split (499 charters; `cdc-12` in `VOLUMES`), OCR corrections, word flags, 125 field moves, 92 scan readings, 5 dates by hand, 12 charters in `non_latin.csv`.
- `01_split.py` (from Vol. XII only; VIII–XI unchanged): small charter numbers in sequence, Summarium heading from 15 pt, `LOST_HEADINGS`, footnotes follow their page after lost numbers, footnotes only as the run of small lines ending a page (sheet marks go with them).
- Order changed: all CDC volumes (I–XVIII, Supplementa I–II) through stages 1–5 before the literature search resumes (CLAUDE.md, `new-volume`, `volume-search`).
- Literature: N. Klaić, Srednjovjekovna Bosna (1994), 51 citations for Vols VIII–XI; 44 more from the `cites.py --cited` candidates (Kampuš 1993 28, Ostojić 1987 5, Lučić 1974 4, Antoljak 1962 3, others 4).
- `cites.py`: page lists read in full, dates skipped in lists, mismatched »Isto« pages flagged, CDS/CDCDS/DZ forms; Majnarić 2021 added (no Vol. VIII–XI references).
- Literature: Obsidio Iadrensis (2007), 56 citations for Vols IX–XI; N. Klaić, Povijest Hrvata u ranom srednjem vijeku (1975), 2.
- `searches.py`: new site `citeform` (CDC citation form, by page or charter number; queries in `next` and `blocked citeform`);
  `volume-search` skill and CLAUDE.md: the step, its reading rule, and prominent scholars' books. Todo 29: ten books to get.
- Vol. XI: Buturac 1984 (dizbi.hazu.hr), Belaj, Benyovsky Latin 2013 and Petrović 2021 downloaded and read: 6 citations
  (XI/3, 268 ×2, 269, 270, 336); 3 works added.
- Vol. XI: Google Books retried for batch 4 (20 charters), and a test search by the CDC citation form (»CD XI, page/number«) on
  Scholar, Books, Hrčak and Academia.edu: 9 citations (Gajer 1978, Balog 2005, Pernjak–Smiljanić 2017, Ostojić 1987, Ivšić 2015,
  Stipišić–Šamšalović 1959 ×2, Klaić 1900 ×2), each checked against the charter's content; 6 works added; 29 search-log lines.

## 2026-12-23
- Vol. XI: Anjou XXXIII, Karbić–Miljan 2012 and Dočkal 1952 downloaded (Academia.edu) and read: 27 Anjou XXXIII citations
  (XI/385–425), Karbić–Miljan for XI/288, 289, 313, 380, Dočkal for XI/381 and IX/326, 336, 381; 2 works added. `anjou.py` reads Anjou XXXIII.
- Vol. XI, literature search batch 4: about 88 citations (Heller 1978/1980/1980b for the whole volume, Anjou XXXI, XXXIII, LIII,
  Lučić 1974, Ivančan 1904, Tkalčić 1886, Pesty 1880, Hrčak works on Obrezina); 6 works added; 5 Hungaricana links; XI/406 and
  XI/326 flagged doubtful, XI/268 confirmed. `cites.py` reads »Cod. XI, 352« and »SCD XI, 21«.
- `searches.py`: four topical searches (`serbian`, `bosnian`, `zadar`, `naples`), each asked only for the charters it fits
  (`selective`); `known` lists only the sites asked for. CLAUDE.md and the `volume-search` skill updated.
- Vol. XI, literature search batch 3: 94 citations, 9 works added (Karbić 2000, Jakšić 1998, Antoljak 1962, Majnarić 2007,
  Sekulić 1990, Klaić 1897, Pesty 1880, Dujmović 2018b, Šišić 1914, Horváth–Huszár 1956); XI/336 flagged doubtful (probably 1 May 1348), XI/486 note extended.
- Vol. XI: Karbić 1999, Jaklinović 2018, Alduk 2022 and Isailović 2019 added and cited (XI/86, 157, 158, 192, 486);
  XI/486 date flagged doubtful (1350 or 1351); user tasks 17, 21, 23, 24 done.
- Vol. XI: Anjou XXX read locally (`anjou.py` FILES): 37 new citations; Piti 2017 and 2022 added to `literature.csv` and
  cited for XI/76, 126, 255; XI/197 = XI/255 (`charter_links.csv`, same); user task 22 done.
- User task 22: Anjou XXXIV is no longer to be saved by hand; it is read on the Hungaricana Library; Piti's two articles given in full with their file links.
- Vol. XI stage 6, batch 2 (20 charters, 15 sites) and the Scholar retry for batch 1: `charter_literature.csv` +119 rows (Anjou
  XXVI, XXVIII–XXXI, XXXIII–XXXIV, Ternovácz 2019, Novak 2011, Vručina 2023, Pajur 2011, 2016 and 2024, Petrić 1996, Pavleš 2010,
  Nagy AO IV, Stipišić–Šamšalović 1959); `literature.csv` +5 (anjou31, anjou33, pajur2011, pajur2023, pavles2010); `charter_images.csv`
  +8; `date_checks.csv` XI/193 confirmed, XI/249 doubtful, XI/216 note extended; `summaries_vol11.csv` doubt for XI/137;
  `user_tasks.csv` task 22 corrected, 23–24 added.
- `anjou.py`: Anjou XXIX (1345) added; new match kind »page+date«.
- `searches.py`: the Internet Archive is asked for only for doubtful, papal and Dalmatian charters (`archive_wanted`); `status` counts
  the sites asked for. Rule added to CLAUDE.md and the `volume-search` skill.
- Vol. XI stage 6, batch 1 (20 charters, 14 of 15 sites; Scholar blocked): `charter_literature.csv` +58 rows (Anjou XXVII–XXXIV,
  Halász 2014, Mirnik 2020, Strukić 2025, Isailović 2016, Birin 2016, Isailović–Jakovljević 2012, Brkanić 2026, Pálosfalvi 2014,
  Lupis–Shala 2023, Acta Albaniae I); `literature.csv` +10 works; `document_overrides.csv` XI/205, 200, 138; `date_checks.csv` XI/205,
  200, 138 corrected, 253 confirmed, 34 and 452 notes extended; `charter_links.csv` XI/205 = 253; `charter_images.csv` 8 Hungaricana records.
- Academia.edu downloads read: `literature.csv` ternovacz2025, vojvodic2023, lala2008; `charter_literature.csv` +5 rows (XI/134, 201–203);
  `cites.py` also reads the prefix »CDCr«.
- `cites.py` reads »Codex diplomaticus, 11/1913: 46, No. 34« and the author-date »Smičiklas 1913, 129, br. 95«.
- Vol. XI stage 5: site rebuilt with VIII–XI (1,910 charters, 434 places); no code change.
- Vol. XI stage 4 (blind second reading of 50 charters): `classification_overrides.csv` rows for XI/9, 10, 97, 132, 368,
  384, 387, 463, IX/249, X/97 (Dubrovnik register copies: Town or commune, Transcript); `date_checks.csv` XI/380 and 482
  doubtful; `summaries_vol11.csv` XI/154 and 380; `place_mentions.csv` XI/432 P[re]lacha, XI/380 Curdig[ra]n.
- `classify.py`: a transcript or confirmation read from a cartulary (»iz kodeksa«, »u Liber priv.«) is »From a manuscript
  book« (19 charters, VIII–XI).

## 2026-12-22
- Vol. XI stage 3: `summaries_vol11.csv` (487), 1,000 `place_mentions.csv` rows, 22 `places.csv` rows (pl-1342–1363),
  32 `issue_place_ids.csv` rows, printed forms Zagreba, Avignonn, Bu dimu, Lastovo in `issue_places.csv`, 65 `prices.csv`
  rows, 2 `charter_links.csv` rows, Vol. XI `classification_overrides.csv` rows, Halász–Miljan cited for XI/91.
- `classify.py`: archive rules for Clement VI supplications, »E/Is reg. an.«, M. O. D. L., »kr. ug. drž. arkiv«,
  »Lib. stat. capit. Zagrab.«, Acta cap. antiqua, Zichy, Senj, Krapina, Pag, Ozalj; tradition rules for supplication
  registers, Testamenta Notariae, Diversa notariae, »Diver sa«, Descr. della mensa, Ruić, Bartoli Zbornik, »Doslovni
  izvadak«, »prepisa«; printed works Bremond, Bullarium, Cod. dipl., vármegye, »Farlat«.
- Vol. XI Hungaricana: the other 65 DL numbers looked up; 64 `charter_images.csv` rows (72 for XI in all), XI/253
  flagged doubtful in `date_checks.csv` (archive 1356, edition 1346); user task 16 done.
- Vol. XI stage 2: 23 date overrides, 37 `date_checks.csv` rows, 55 `dates_read.csv` rows, 46 `charter_links.csv`
  rows (XI/31 = CDC IV no. 162), 8 `charter_images.csv` rows, Porčić 2017 texts for 9 charters (`editions.csv`,
  `edition_texts/`, `charter_literature.csv`), Kekez 2011 cited for XI/31; user task 16.
- `check_dates.py`: quinquagesimo and other 1340s–50s forms, more feasts, »Datum feria …« no longer dropped,
  »decima tercia« indictions.
- `01_split.py`: a date range is stored by its first date; days written »29 oktobra«, »9, oktobra«, »10- decembra«,
  »octobra« are read (VIII–X: only stored dates changed, as their overrides already had them).
- `porcic.py`: glyph 102 decoded as І.
- Vol. XI stage 1: split (487 charters), 244 field moves, 3 date overrides, 47 parser flags closed, 169 text restored,
  8,072 words read on the scan (`ocr_corrections_vol11.csv`), 8 charters in `non_latin.csv`.
- `02_build_db.py`: Vol. XI in `VOLUMES`; OCR corrections are applied to footnotes too.
- `01_split.py`: skips the upper-case »DODATAK« heading, blank pages (`BLANK_PAGES`, XI p. 645) and accepts a
  bracketed year in the heading (XI/417).
- Internet Archive full text works but answers only after about a minute; user task 12 closed, skill note changed.
- X/474: Antunica 2020 added to the literature and cited; »Punte« linked to Pelješac (still doubtful); user task 15 closed.
- Search log: Porčić 2018 read for X/222 (imperial documents only; nothing to cite).
- Search log: X/474 Ston and Rât leads read (nothing to cite); user task 15 (Antunica 2020 thesis) added.
- Search log: Scholar run for the last 11 blocked Vol. X charters (nothing new); user task 11 closed.
- Search log: second retry of the blocked Vol. X sites; Scholar (11) and the Internet Archive (117) still blocked, logged.
- X/181 redated to 23 December 1303 (Benedict XI, the same letter as VIII/59); link made certain, summary corrected.
- IX/315 (20 March 1329) and VIII/121 (22 April 1307) dates checked again and kept; the Petrović 2021 rows say that he
  follows the edition's dates.
- Bećir 2022 appendix tables 2–3 read: X/215's row corrected (he does cite the will, table p. 299); X/342 and X/364 rows
  given printed pages. The other 16 Vol. VIII–X references there were already cited.
- Halász 2009b appendices II/III added to 16 Vol. X citation rows (X/014–431) and a new row for IX/139 (II.1.4).
- Kekez 2011's differing readings checked in the Latin: VIII/278, VIII/342, IX/288, IX/353 summaries stand (IX/353's
  summary filled out: one-year pledge as surety for Petar son of Henrik); the five Kekez rows say what the text shows.
  X/312 »Bypouch« linked doubtfully to Lipovec (pl-1218); Dickenmann 1939 cited for X/312.
- X/414: Hungaricana photographs (DF 230476) looked at; the place name is not legible in them (note and `review.md`).
- Places of issue: VIII/422 → Vasvár (new pl-0071; the chapter of St Michael »de Castro ferreo«, not Pécs); X/414
  »Magnalak« → Madžarevo (Magyarlak; new pl-0072), doubtful, the project's conjecture; Engel 2021 cited for it.
- Summaries corrected: IX/165 (Balian formerly archbishop of Rhodes, not Kalocsa), VIII/457 (buyer Radin, not Radina;
  he buys half in Daniel's name). Their doubts and VIII/422's are cleared.
- Dates settled for nine charters flagged from the literature: VIII/109 → 6 June 1291 (VII/28 printed again; Wenzel 1874
  added to `literature.csv`), IX/088 → 14 Oct 1322 (original DL 49 620, Hungaricana link), IX/180 → 6 Feb 1325, IX/437 → 1324;
  VIII/023, IX/247, IX/248, X/182 kept with reasons (`date_checks.csv`, `document_overrides.csv`, `charter_links.csv`).
- `cites.py --cited`: reads every work already cited for the given volumes that has a local PDF (folder or file named by
  its key; nekic2015 → its thesis) and lists only charters it refers to without a row. References now also read: a page
  without »str.« before »nr.«, page ranges and numbers beyond the volume as pages, every charter starting on a cited page,
  lists and ranges after a number (»dok. 62, 64–65, 123–129«, »dok. 31, str. 33–34 (1302.); dok. 34«), a page after the
  number (»no. 384, 466«), »ibid. vol. 8, no.«, and OCR commas (»vol,«, »no,«).
- Vols VIII–X: 790 citation rows from 41 works already cited (VIII 303, IX 330, X 157; 572 charters), each passage read; the
  X/368 inventory row corrected (»Or. mancum« belongs to the entry before). Date doubts from the literature in
  `date_checks.csv` (VIII/023, 109, IX/088, 180, 247, 248, 437, X/182; IX/010 confirmed); VIII/422 place and IX/165,
  VIII/457 summaries flagged doubtful; open items listed as one checklist in `docs/review.md`.
- `manual.py set` no longer overwrites a filled field silently: it shows old and new and needs `--replace`.
- `searches.py have WORDS|URL`: is a work already in `literature.csv`, `sources/` or the search log (before downloading).
- New `pipeline/cites.py`: the charters of a volume a local PDF cites (numbers, pages, ibid.), marked cited or new.
- `pdfgrep.py`: pages of Latin Extended garble (»ŗřǯȱ«) are also read by OCR.
- Skills: `volume-search` gets the new tools, »read a work once for the whole volume«, the query rules (Google grouped
  OR, RI-OPAC, Scholar's robot check) and »one job per session, then /clear«; CLAUDE.md tools list updated.
- Vol. X: `cites.py` run on the works read today: Halász 2009 appendices cited for 14 more charters (X/467 date doubt
  resolved: her n. 148 means no. 468), Kampuš 1993 for 7 more, Nekić 2015 for X/170.
- `searches.py`: `blocked SITE` prints that site's search addresses for its blocked charters; CEEOL, ResearchGate and
  RI-OPAC queries use the rarest single name of each charter (Google finds nothing for `(A B) OR (C D)` when one group
  has no hits; RI-OPAC has no OR).
- `pdfgrep.py`: pages whose text layer is mostly capitals (shifted font codes) are read by OCR.
- Vol. X retry of the blocked searches (JSTOR, CEEOL, ResearchGate, RI-OPAC, Hrčak, repositories, full view, Scholar):
  new literature `novak2008`, `halasz2009b`, `nekic2015`, `nekic2021`; new citations of `petrovic2021`, `gulin1983`,
  `kampus1993`, `pisk2011b`, `karbic2008`, `skrinjar2015`; Kampuš rows for X/057, 062, 064, 065 rewritten with notes.
  Begonja 2017 newly cited for X/023, 052, 060, 281, 382, 388, 436 (rows for X/207, 329, 332, 370 rewritten).
- Vol. X literature search, batch 25 (X/451–473, the last 15 charters, 15 sites): Anjou XXVI regests for X/464, 470,
  472 and Anjou XXV for X/452; Hungaricana links for X/451, 452, 470; new literature `klaic1904`, `fraknoi1863`,
  `fejer8_7`; new place Marija Bistrica (pl-1341), X/470 Raphanoch linked (doubtful); X/470 and X/451 flagged.

## 2026-12-21
- Vol. X: newer edition texts for X/387, 389, 438 (Popić & Bećir 2022, docs. 48–50); X/438 redated to 15 May 1342; X/389
  summary vote corrected (34 to 32); new literature `popicbecir2022`, `nikolicjakus2026`, `begovic2023`, `giamboni2025`,
  `maleth2020`.
- Vol. X literature search, batch 24 (X/407–450, 20 charters, 15 sites): newer edition for X/427 (Lučić 1977), Anjou XXV
  regests for X/446–449, Hungaricana links for 6, new literature `andric2010`, `koszta2007`, `fabijanec1999`,
  `szeberenyi2012`, `szeberenyi2012b`, `heller1977`, `skok1926`, `petkovic2006`, `zsoklt7`; X/424 and 447 flagged
  (original or copy).
- Vol. X literature search, batch 23 (X/374–405, 20 charters, 15 sites): Anjou XXIV regests for 16, Hungaricana links
  for 10, new literature `popicbecir2020`, `janekovic2019`, `lucic1969`, `becir2021b`, `karbic2008`, `birin2009`, `batelja2012`, `brkanic2026`;
  X/396 date flagged doubtful.
- `anjou.py` also reads the local Anjou-kori oklevéltár XXIV (1340, `piti_aoklt24` → `piti2000`).
- `searches.py`: new site `mdz` (digitale-sammlungen.de), searched once per batch; `next` builds its query from single
  rare Latin name forms (MDZ misreads grouped OR queries). Batch 22 logged on it; `nagy_ao3` now links its MDZ copy.
- Vol. X literature search, batch 22 (X/326–373, 21 charters, 302 log entries): literature `jelic1898`, `anjou_supp2`,
  `seletkovic2018`, `brkovic1991`, `lucic1979`, `fabijanec2004`, `markovic_ratac`, `stipisic_samsalovic1959` (first
  citation); `novak1954` given journal and pages; citations for 17 of the 21 charters; Hungaricana links for X/330, 333,
  335, 371–373; user task 7 (Jerković thesis).
- `pdfgrep.py`: pages whose text layer is mostly non-letters (a font without a Unicode map) are OCR'd too.
- Vol. X literature search, batch 21 (X/275–323, 20 charters, 280 log entries): literature `petric1996`, `pavles2022`,
  `nikolic_nasjezik34`, `matijevicsokol2014`, `skreblin2024`; 25 citations; 8 new Hungaricana links; X/275 date 30 → 29 January 1338 (override, date check);
  X/319 date confirmed; link X/297 answers X/284; user tasks: 5 closed, 6 added (Hrčak).
- `searches.py`: CEEOL, JSTOR, ResearchGate/CORE and RI-OPAC searched once per batch (`next` prints combined
  queries from each charter's two rarest names); new `blocked` (blocked sites still to retry, by site) and `todo`
  (what only the user can do, new table `data/manual/user_tasks.csv`, 5 open tasks).
- `check_dates.py`: number words with a capital (»M°CCC°XXXmo Septimo«) are read; X/236 now 1337, agreeing with
  the stored date (Vol. X dates differing: 21 → 20; Vols. VIII and IX unchanged).
- New `pipeline/zip_pdf.py`: takes only real PDFs out of a downloaded zip into `sources/secondary/<key>/`.
- CLAUDE.md and the `volume-search` skill: the once-per-batch rule, `blocked`, `todo` and `zip_pdf.py`.
- New `pipeline/anjou.py`: matches CDC charters to the regests of the local Anjou-kori oklevéltár PDFs (XVIII,
  XXV thesis, Supplementum II) by CDC citation, CDC page, DL/DF number and date. Leads written to
  `data/review/anjou_vol08.csv`, `anjou_vol09.csv` and `anjou_vol10.csv` (numbers only, no regest text). Documented
  in CLAUDE.md and the `volume-search` skill.
- Vol. X literature search, batch 20 (X/252–274, 20 charters): `charter_searches.csv` +280 (182 lines, groups);
  `literature.csv` +8 (zivkovic2012, coskovic2013, bogovic1983, bogovic1988, bogovic2015, bolonic1973, loncaric2003,
  marasovicalujevic2022); `charter_literature.csv` +32; `charter_images.csv` +6 (X/253 ×2, 254, 265, 267, 269);
  `place_mentions.csv`: X/265 Peturkegoricha → pl-1326 (doubtful); `date_checks.csv`: X/266 doubtful, X/272–274 confirmed.
- Batch 20 downloads read: `literature.csv` +3 (krstic2016, zivkovic2011, vidas2015); `charter_literature.csv` +7
  (X/265, X/252, X/259, 261–264).
- Batch 20, Internet Archive retry: `charter_searches.csv` +20; `literature.csv` +2 (brozovic1978, ostojic1964);
  `charter_literature.csv` +7 (X/265, X/266 ivancan1933, X/259, 261–264).

## 2026-12-16
- Vol. X: Hungaricana Library retried for X/183, 193, 194, 196, 203, 207, 215: `charter_searches.csv` +7 (nothing).
- X/236 and X/239: text from Jakubovich & Pais 1929, no. XXXI:
  - `editions.csv` +2; `edition_texts/cdc-10-0236.txt` and `cdc-10-0239.txt` (+README).
  - `literature.csv` +1 (jakubovichpais1929); `charter_literature.csv` +2.
  - `date_checks.csv` X/236 confirmed; `summaries_vol10.csv` text hashes refreshed.
- Vol. X batch 19 completed:
  - `charter_searches.csv`: +129 lines (20 charters × 14 sites).
  - `literature.csv`: +6 (adamcek1980, petric2010, korac2013, bracanovic2019, salopekbogavcic2022, racki1872).
  - `charter_literature.csv`: +27.
  - `charter_images.csv`: +9; X/233 and 238 merged with earlier rows.
  - `places`: +2 (pl-1339 Varaždinske Toplice; pl-1340 Orljavica, doubtful); `place_mentions` linked for X/219, 223 and 233.
- X/232 redated to 1437-03-18:
  - `document_overrides.csv` and `date_checks.csv` (corrected), after Korać 2013.
  - `summaries_vol10.csv`: year corrected in both languages.

## 2026-12-15
- Vol. X: Hungaricana Library retried for 7 batch-18 charters, still failing: `charter_searches.csv` +7 `blocked`.
- Vol. X batch 18 leads: `charter_literature.csv` +1 (X/215 becir2022, identification the project's own),
  `charter_searches.csv` +3 (X/194 ×2, X/215).
- Vol. X batch 18 completed: `charter_searches.csv` (+109 entries, many for several charters), `literature.csv` (+5:
  fermendzin1892, eubel1913, halasz2014, gulin1983, ivancan1933), `charter_literature.csv` (+11: X/180, 185, 189 ×2,
  206, 208, 211, 214, 217 ×2), `place_mentions.csv` (X/189 note: Koszta's Vaska-Szentmárton).
- Vol. X: Weisz 2013 read: `literature.csv` (+1), `charter_literature.csv` (+3, X/180, 189), `date_checks.csv` (X/189
  doubtful: 24 March or 24 April), `charter_images.csv` (X/189 note), `place_mentions.csv` (notes).
- Vol. X batch 18 (first pass): `charter_searches.csv` (+137), `charter_literature.csv` (+23), `literature.csv` (+3:
  pavles2006, halasz2009, vidal_benoit12), `charter_images.csv` (+10), `date_checks.csv` (X/181 doubtful),
  `charter_links.csv` (X/181 same as VIII/59, doubtful), `places.csv` (+3: pl-1336–1338), `place_mentions.csv` (+6).
- Vol. X: Marijan 2026 read: `literature.csv` (+1), `charter_literature.csv` (+1, X/167), `place_mentions.csv`
  (X/167 Thernoch → Turopolje, doubtful), `charter_searches.csv` (+2).
- Vol. X batch 17: `charter_searches.csv` (+280), `charter_literature.csv` (+28), `literature.csv` (+5: karbic1991,
  minieri1883, yver1903, antolkovic2020, tkalcic1886), `charter_images.csv` (+9).
- `places.csv`: Tordas (pl-1335); `place_mentions.csv`: X/164 Tordus, X/166 Marowcha and Globochicha (doubtful).
- `summaries_vol10.csv`: X/150 summary corrected.

## 2026-12-10
- Vol. X: Rilović 2026 thesis read: `literature.csv` (+1), `charter_literature.csv` (+9: X/82, 137, 148, 186, 224, 225,
  271, 286, 442), `charter_searches.csv` (+2).
- Vol. X batch 16 downloads (Ćulibrk 2021, Grčević 2019, Miroslavić 2020, Ječmenica 2010, Nikolić Jakus 2008, Villanti):
  `literature.csv` (+6), `charter_literature.csv` (+11: X/108 ×3, X/137, 163, 225, 271 ×2, 286, 442 ×2), `charter_searches.csv` (+6).
- Vol. X stage 6, batch 16 second pass (other sites): `literature.csv` (+5: acta_albaniae1, jazu_rjecnik2, sidak1981,
  kresic2016, farlati7), `charter_literature.csv` (+9: X/108 ×4, X/113, X/120 ×2, X/147 ×2), `charter_images.csv` (+1:
  X/147), `charter_searches.csv` (+195).
- Vol. X stage 6, batch 16 (X/94–149, 20 fresh charters; few sites): X/108 text from Porčić 2017 no. 54
  (`editions.csv`, `edition_texts/cdc-10-0108.txt`, README) and its summary rewritten; `charter_literature.csv` (+9:
  Anjou XVIII ×7, Porčić, MES III), `literature.csv` (+mes3), `charter_images.csv` (+5), `charter_searches.csv` (+12),
  `date_checks.csv` (+1: X/134 doubtful, indiction).
- Vol. X stage 6, batch 15 (X/31–91, 20 fresh charters; partial site coverage): `charter_searches.csv` (+81),
  `literature.csv` (+1: mastrovic1989), `charter_literature.csv` (+17), `charter_images.csv` (+11), `date_checks.csv`
  (+1: X/73 doubtful). Then, on the user's yes: `literature.csv` +tkalcic1879, +vrucina2022; `charter_literature.csv` +2 (X/74, 89).
- Vol. X stage 6, batch 14 (X/17–61, 20 fresh charters; partial site coverage): `charter_searches.csv` (+~100 lines),
  `literature.csv` (+9: stojanovic1929, dad2021, bosna2026, wertner1897, mirnik2020, kampus1993, dujmovic2018,
  benyovsky2021, anjou43), `charter_literature.csv` (+17), `charter_images.csv` (+3: X/57 ×2, X/61), `places.csv` (+2:
  Stupčanica, Novska), `place_mentions` links for X/22, 27 (doubtful); X/29 redated to 15 August 1332
  (`date_checks.csv`, `document_overrides.csv`).
- Vol. X stage 6, batch 13 (20 fresh charters, 14 sites): `charter_searches.csv` (+280 lines), `literature.csv` (+10:
  ivic2016, gulin1988, skunca2007, kampus1990, begonja_nikolic2019, skok1971, wenzel1874, anjou25, anjou19, anjou37),
  `charter_literature.csv` (+19), `charter_images.csv` (+6: X/3, 8, 14, 457, 467; X/456), `places.csv` (+2: Stupin,
  Pridisinc), `literature.csv` (+2 after the downloads: strukic2025, vrkic2017; cited for X/467, X/15; +2 from the user's downloads: gunjaca_tiniensia2, cirkovic1964, for X/6, X/474; anjou26 and saric_susak2014: Anjou XIX no. 733 for X/457, XXVI no. 94 for X/467, the St Nicholas register for 26 charters of Vols. VIII–X); `charter_images.csv` X/467 DL 35850 now `charter`; `summaries_vol10.csv` X/467 (son of the late palatine),
  `place_mentions.csv` (X/456 Predesinch and X/467 Moroucha linked, doubtful), `issue_place_ids.csv` (X/6 Valle Stelpone =
  Stupin, doubtful), `summaries_vol10.csv` (X/456 seller's name and coin).
- Vol. X stage 6, batch 12 (20 fresh charters, 14 sites): `charter_searches.csv` (+280 lines), `literature.csv` (+6:
  dobronic1952, dokoza2015, zugaj1996, pavles2014b, pisk2011b, plese2011), `charter_literature.csv` (+20, two for X/394; X/414 hrg1977 page corrected),
  `charter_images.csv` (+8, one older X/399 row replaced), `places.csv` (+1: Velike Sredice), `place_mentions.csv`
  (X/349 Zredahel linked), `date_checks.csv` (X/349, 426 confirmed), `summaries_vol10.csv` (X/345, 426).
- Vol. X stage 6, batch 11 (20 fresh charters, 14 sites): `charter_searches.csv` (+280 lines), `literature.csv`
  (+12: novak1954, lokmer2015, mazuranic1908, porcic2017, anjou52, hrncic1941, kosanovic2013, majnaric2005,
  nikolicjakus2018, ortvay1892, dazd_krsevan, dazd_dominik), `charter_literature.csv` (+24), `charter_images.csv` (+4),
  `places.csv` (+2: Dračevo Polje, Butina by Nadin), `place_mentions.csv` (3 links), `date_checks.csv` (X/301
  corrected; X/311, 321, 322, 331, 343 confirmed).
- X/301 redated from 1338 to 29 September 1368 (`document_overrides.csv`, `date_checks.csv`), after Anjou LII no. 739,
  Zsigmondkori oklevéltár V and Végh 2006 (+2 literature, +2 citations).
- Batch 11 additions: `literature.csv` (+2: bartulovic2022, pavicic1968), `charter_literature.csv` (+4, X/334, 339),
  `charter_searches.csv` (5 lines updated).
- Porčić 2017 taken over for 23 more charters of Vols. VIII–X (`editions.csv`, `edition_texts/`, README,
  `charter_literature.csv` +23); new `pipeline/porcic.py` (list the CDC charters in the book, decode its Cyrillic font).
  Dates after Porčić in `document_overrides.csv` / `date_checks.csv`: VIII/18, 19, 66; IX/177; X/174, 204, 222; IX/363
  back to 14 December 1328. Summaries of 15 charters rewritten from the readable Cyrillic; 12 place quotations moved to
  the new spellings.
- X/337: text replaced by Porčić 2017 no. 55 (`editions.csv`, `edition_texts/cdc-10-0337.txt`); summary rewritten
  (markets, not silver); `porcic2017` gets the SANU repository link.
- From files the user downloaded: `literature.csv` (+3: nekic1997, jurinic2021, vrucina2023), `charter_literature.csv`
  (+4, X/321, 334, 339, 343), `charter_searches.csv` (9 lines updated).

## 2026-12-09
- Vol. X stage 6, batch 10 (20 fresh charters, 14 sites): `charter_searches.csv` (+280 lines), `literature.csv`
  (+4: hilje1995, dundovic2025b, palosfalvi2014, csanki1894), `charter_literature.csv` (+24), `charter_images.csv`
  (+4), `places.csv` (+4: Kloštar Podravski, Pašijan, Koprivnički Bregi, Csókakő), `place_mentions.csv` (10 links),
  `date_checks.csv` (X/202 confirmed 5 August, flagged; X/284 note).
- Vol. X stage 6, batch 9 (20 fresh charters, 14 sites): `charter_searches.csv` (+225 lines), `literature.csv`
  (+3: pavles2024, blagay1897, por1894), `charter_literature.csv` (+24), `charter_images.csv` (+12),
  `places.csv` (+3: Račica, Tovarnik, Vinodol by Hrastovica), `place_mentions.csv` (6 links); X/188 date
  27 February 1336 (`document_overrides.csv`, `date_checks.csv`). Then Gavrilović 2025 (Academia) read and cited for
  X/184 (`literature.csv` +1, `charter_literature.csv` +1, `date_checks.csv` X/184 confirmed 7 January).
- `pipeline/pdfgrep.py`: pages without a text layer are OCR'd with Tesseract once (in parallel), cached, and
  their hits marked `(OCR)`; `--no-ocr` skips it.
- Vol. X stage 6, batch 8 (20 fresh charters, 14 sites): `charter_searches.csv` (+280), `literature.csv` (+8),
  `charter_literature.csv` (+21), `editions.csv` and `edition_texts/cdc-10-0119.txt` (Lučić 1977),
  `charter_images.csv` (+4), `charter_links.csv` (+1), `places.csv` (+2: Prgovo, Obrovac by Zadar),
  `place_mentions.csv` (X/93, 107, 119), `summaries_vol10.csv` (X/77, 107, 119), `date_checks.csv` (X/119).
- Vol. X stage 6, batch 7 (batch 1's 20 charters on the newer sites): `charter_searches.csv` (+182 rows; archive
  and regesta `blocked`), `literature.csv` (+3: buric2009, kekez2008, nagy_ao3), `charter_literature.csv` (+10:
  X/10, 76, 87 ×2, 117 ×2, 350, 352, 361, 422).
- `pipeline/pdfgrep.py` (new): search the local PDFs, text cached in `sources/.textcache`. `searches.py`: `known`
  (what is recorded for a charter) and `batch` (log many results from a CSV). CLAUDE.md, skill `volume-search`.
- Vol. X stage 6, leads downloaded by the user: `literature.csv` (+4: ovcar2019, skrinjar2015, anzulovic_bibinje,
  brgles2011), `charter_literature.csv` (+18: X/1, 9, 13, 26, 41, 56, 115, 178, 220, 235, 349, 362, 379, 381, 384,
  385, 397, 414), `place_mentions.csv` (X/41 Bibinje, X/56 Studeno on Pag; X/13 note).
- `pipeline/searches.py`: 14 sites (added library, ceeol, jstor, archive, fullview, repositories, researchgate,
  regesta) with search addresses; `next --fresh` lists only charters not yet searched. Rule in CLAUDE.md,
  skills `volume-search`, `new-volume`.
- Vol. X stage 6, batch 6 (20 charters, 14 sites): `charter_searches.csv` (+280 rows), `literature.csv` (+9:
  becir2022, jaksic1991, hrg1977, skunca2021, skok1950, ivsic2014, pavles2011, pajur2016, piti2007),
  `charter_literature.csv` (+21, incl. X/90, 249, 364, 430), `charter_images.csv` (X/50, 414, 418, 431, 468),
  `places.csv` (+2: Žman, Sveti Petar Orehovec), `place_mentions.csv` (links for X/9, 13, 51, 430, 458, 468).
- `pipeline/searches.py`: Google Scholar added as a sixth site (`scholar`); rule in CLAUDE.md and skills
  `volume-search`, `new-volume`.
- Vol. X stage 6, batch 5 (20 charters): `charter_searches.csv` (+120 rows), `literature.csv` (+11),
  `charter_literature.csv` (+29, incl. X/147, 190, 266, 419), `charter_images.csv` (X/308 ×2, 351, 359, 360,
  376, 378, 384, 394, 395).
- Vol. X stage 6, batch 4 (20 charters): `charter_searches.csv` (+100 rows), `literature.csv` (+7: Zichy I,
  Sorić 2008, Pavleš 2014, Heller 1978, Heller 1980 II, Brdarić 1993, Jakovljević 2015), `charter_literature.csv`
  (+25), `charter_images.csv` (X/70, 101, 106, 114, 121, 129, 131, 132, 192).
- Vol. X stage 6, batch 4 follow-up: `literature.csv` (+2: Dickenmann 1939, Novak 2011), `charter_literature.csv` (+3: X/106, 114, 132).
- Vol. X stage 6, batch 3 (20 charters): `charter_searches.csv` (+100 rows), `literature.csv` (+14: Sebők 2005
  and 13 studies), `charter_literature.csv` (+30), `charter_images.csv` (X/37, 45, 49, 309, 435),
  `date_checks.csv` (X/37 corrected, X/49 doubtful), `document_overrides.csv` (X/37 → 1333-01-09),
  `summaries_vol10.csv` (X/32).
- Vol. X stage 6, batch 2 (20 charters): `charter_searches.csv` (+100 rows), `literature.csv` (+13: Anjou-oklt.
  XVII–XXIII and six studies), `charter_literature.csv` (+24), `charter_images.csv` (X/78, 116, 136, 165, 191,
  216, 316), `date_checks.csv` (X/158 corrected, X/282, 353), `document_overrides.csv` (X/158 → 1335-05-17),
  `summaries_vol10.csv` (X/136, 158), `prices.csv` (X/295).
- Vol. X stage 6, batch 1 (20 charters): `charter_searches.csv` (+103 rows), `literature.csv` (+17),
  `charter_literature.csv`, `charter_images.csv` (X/76, 350, 352, 361, 410, 415), `date_checks.csv`
  (X/76, 87, 352, 390, 419), `places.csv` (pl-1311–1316), `place_mentions.csv` (X/117, 415, 422),
  `issue_place_ids.csv` (X/117 now Sátoraljaújhely), `summaries_vol10.csv` (X/95, 117, 419).
- `gazetteer.py`: OpenStreetMap search also covers Slovakia and Romania.
- Vol. X stage 5: site rebuilt with Vol. X (1,423 charters, checks passed); no code change.
- Vol. X stage 4: `classify.py` archive rules (Posedarje, Körmend, Eisenstadt no longer lose to "Other";
  "listine kaptola zagrebačkog" and *Vjesnik zem. arkiva* no longer mean Zagreb; *Liber stat. cap. Zagrab.*
  is a manuscript book in Zagreb). `02_build_db.py` place of writing after a hyphen, footnote mark or
  bracketed gloss. `check_dates.py` reads *medium quadragesime* (Wednesday after Laetare).
- Data: X/49 and IX/416 dates corrected (`document_overrides.csv`, `date_checks.csv`, X/133 confirmed);
  X/97 issuer and act; summaries X/14, 22, 97, 250, 447; X/348 place of writing.
- `docs/second_reading.md`: "form" defined (a later transcript is tradition, not form).
- Vol. X stage 3: `summaries_vol10.csv` (474), `place_mentions.csv` (Vol. X from the Latin),
  `classification_overrides.csv` (issuer, act, archive, tradition), `prices.csv` (+99),
  `charter_links.csv` (+2), `places.csv` (+52), `issue_place_ids.csv` (+59), `charter_literature.csv`
  (Engel for X/32, 322, 331, 333).
- `web/js/i18n.js`: currency unit `du` (gold ducat / zlatni dukat).

## 2026-12-08
- Vol. X stage 2: `check_dates.py` reads 1330s–40s years (trigesimo, XXXmo, XL, quadragesimo), two-word
  regnal years, Benedict XII and Clement VI, more movable Sundays, "Anno eiusdem nativitatis".
- `01_split.py`: `SWAPPED_PAGES` (Vol. X, PDF pp. 168/169); `ocr_check.reading_order` used by `ocr_check.py`
  and `flag_uncertain.py`. X/102–104 re-split; 54 rows of `ocr_corrections_vol10.csv` carried over.
- `validate.py`: the backward-link check skips citing charters dated as a range.
- Data: Vol. X `date_checks.csv` (40 rows), `document_overrides.csv` (+27), `dates_read.csv` (+66),
  `charter_images.csv` (+53), `charter_links.csv` (+60), `field_text.csv` (X/5, X/6 footnotes),
  `editions.csv` and `edition_texts/cdc-10-0405.txt` (Halász–Miljan 2014, no. 6), `charter_literature.csv`.
- X/284 text: XVII. -> XVIII. read on the scan.
- Vol. X: 8,997 doubtful words read on the scan (`ocr_corrections_vol10.csv`, rule `checked_on_scan`):
  5,280 changed, 3,699 right as they stood, 17 unreadable. Word flags regenerated.
- Vol. X: 33 `field_moves.csv` start phrases updated to the corrected text; 51 rows added (footnotes and
  editor's remarks in the texts of 14 charters; date lines and summaries left in the texts of X/49, 57, 84,
  148, 292, 450, summary of X/297). Six dates in `document_overrides.csv`; 66 parser flags closed in
  `review_decisions.csv`.
- Vol. X: specks in 13 Latin words and X/268 (remark, "misi.", Çoillo) read on the scan.
- Vol. X (1332–1342) started: split into 474 charters (`cdc-10-NNNN`), OCR corrected and flagged;
  ~200 rows in `field_moves.csv`, `non_latin.csv` (8 charters), date of X/295 in `document_overrides.csv`.
- `01_split.py`: where a lost number's date line is garbled too, cut at a date-shaped line followed by an
  italic summary (X/295). VIII and IX split unchanged.
- `02_build_db.py`: vol. X in `VOLUMES`; the editor's remarks (Drugi rukopis, Signum not., Slijedi
  listina …) are taken out of charter texts into the footnotes, with the words they stood before, in all
  volumes (682). 309 summary hashes of VIII and IX updated (only the remarks changed).
- `place_mention.source` may be `footnotes` (schema, `validate.py`); IX/68 Senj moved there.
- Skill `volume-search` and `pipeline/searches.py`: every charter checked on five sites, logged.
  VIII/27 and /28 cite Marek 2016 (VIII/27 named there as written in Vienna).
- VIII/27 place of writing: Vienna, not Vienne, as for its twin VIII/28. Both now cite Skorka 2013
  (`skorka2013`) and are no longer marked doubtful.
- `/new-volume` takes a PDF file name; books other than CDC are surveyed before anything is run.
- Tools `build`, `show`, `manual`, `page`, `text_checks`, `gazetteer`, `reading`, `batches` in `pipeline/`.
  Volume instructions moved from `CLAUDE.md` into six skills; `charter-reader` agent (Sonnet). No data changed.
- Engel used (permission confirmed): 37 more names mapped, 20 places added; `engel2021` cited on 47
  charters. Rules updated; original CSV files stay uncommitted.
- 100 places added; 1,260 of 2,034 named places mapped. IX/99 moved to Ruma.
- The three texts from newer editions are in the repository, with their references (permission
  confirmed by the user).
- Places named now come from the charter texts: 2034 names (1077 mapped), up from 545. New
  `pipeline/mentions.py` and `docs/place_mentions.md`; `place_mention` has a `source` column; page
  wording updated in both languages. IX/449 reading corrected.
- Issuer (18) and type of act (62) corrected after reading all charters against the new summaries.
- Splitting faults fixed: text ends recovered from source notes (12 charters), footnotes moved (3),
  Q for Ç corrected (4); affected summaries updated. `at=join` now works across fields.
- Summaries of all 949 charters rewritten from the charter texts, in English and Croatian (new
  `summaries_vol08/09.csv`, `pipeline/summaries.py`, `docs/summaries.md`; old `summaries_en_*` removed).
  The site shows them, with the editor's printed summary underneath.
- VIII/266 redated to 6 November 1312; VIII/320 and IX/435 marked doubtful.
- New `pipeline/second_reading.py` and `docs/second_reading.md`; the blind second reading is now a
  rule in CLAUDE.md.
- Blind second reading of the 50 sample charters: 14 English summaries, 11 categories, one pledge, two
  places of writing corrected; VIII/239 marked doubtful. Wider faults fixed: 12 date lines whose place
  was not read; 14 sources wrongly labelled "from a printed work".
- Places: 31 more places of writing and 39 more named places mapped (39 new places);
  new `issue_place_ids.csv`.
- New `pipeline/sample.py` and `data/review/sample_01.csv` (accuracy sample of 50 charters).
- People pilot: `persons.csv`, `person_mentions.csv`, tables `person`, `person_mention`; quotations
  checked by `validate.py`. Not shown on the website.
- Newer editions replace the CDC text: IX/421 (Halász–Miljan 2014), VIII/448 and VIII/324 (Popić–Bećir
  2023); VIII/448 redated to 1 June 1315. New `editions.csv`, `edition_texts/`, table `edition_text`;
  charter pages and charts list the editions used. IX/421's year flagged (archive says 1321).
- Categories: new "form" (new act, confirmation, transcript); 99 confirmations and transcripts given
  their underlying act; "original or copy" became what the printed text rests on (unknown 394 to 2);
  more archives recognised (unknown 409 to 175); six double printings counted once in maps and charts.
- IX/256 redated to 1 October 1324 (original DL 38712). Eight English summaries checked against
  published translations; doubt notes on VIII/72, IX/206, IX/421; Klaić (1972) cited.
- Website: connections map (place of writing to places concerned), chart of how far back
  confirmations and transcripts reach, grids of issuer, action and year, and the chain of linked
  charters on charter pages.
- Lost text restored from the page: VIII/285 (most of the charter, with its price of 50 marks),
  IX/164 (end of the act) and the end of the source note of VIII/277. `validate.py` now looks for
  Latin caught in footnotes.
- Cited dates checked: four settled, IX/126 linked to VIII/285, IX/66 marked doubtful (cites Margetić).
- VIII/285 had no month or day (letter-spaced date line): now 31 October, at Buda.
- Issuer category redone from the summaries and the Latin openings (`machine`, unreviewed): new
  values "Private persons" and "County or court official"; unclassified down from 387 to 15.
- Action category fixed. The sale rule matched "biskupu" (kupu); the rules now match word starts.
  Every summary was read and given one of 15 categories (`classification_overrides.csv`, method
  `machine`), replacing 216 "sales" with 130 and 431 unclassified with none.
- Links between charters: 171 in `data/manual/charter_links.csv` (new table `charter_link`), shown on
  charter pages. Sale, auction and pledge sums: 141 in `data/manual/prices.csv` (new table `price`),
  shown on charter pages and in two new charts. `validate.py` checks both.
- Fourteen days the splitter had dropped or misread are corrected (IX/143 is 26 January, not 5).
- Vol. IX: 296 places mentioned in 204 charters (45 new places); boundary walks for nos. 4, 256,
  294, 316 and 457. A source note moved out of the text of no. 294.
- Engel: newer exports stored in `sources/secondary/engel/` (local only); `engel.py` reads them.
- Vol. VIII: footnotes still inside about 25 charter texts moved out; Vol. IX: eight more, and IX/248
  marked for Cyrillic. Eleven Latin words with specks read as diacritics fixed.
- Dates the program cannot read were read by hand (new `data/manual/dates_read.csv`, shown by
  `check_dates.py` as `by_hand_*`). IX/97 redated to 20 June 1323; IX/217 marked doubtful.
- Five date ranges now stored by their first day (VIII/168, 182; IX/201, 213, 472).
- CLAUDE.md: the checks every new volume gets.
- Roadmap: publishing put off; a server and database option added.
- Vol. IX: about 4,260 doubtful words read on the scan, about 2,590 of them corrected.
- Vol. IX: footnotes, notes on the back, printer's marks and page numbers still inside charter texts
  moved out (`field_moves.csv`).
- Vol. IX: eight charters with Cyrillic or Glagolitic marked unreliable (new
  `data/manual/non_latin.csv`, read by `flag_uncertain.py`; interface message updated).
- `scan_check.py` no longer puts words already read on new sheets.

## 2026-12-07
- README written: contents, how far to trust the text, build steps, sources and rights.
- VIII/426 redated from 29 March 1319 to 29 March 1413 (John XXIII; Popić and Bećir 2023). The
  comparison page gives a far-off year its own panel.
- Matijević (1937) added to the literature; its redatings concern Vols. IV and V.
- Volume IX added: 474 charters (1321-1332) with checked summaries, English machine summaries,
  15 corrected and 10 doubtful dates, 61 Hungaricana links, 18 places of issue.
- Vol. VIII: no. 361 redated to 1317; nos. 20, 124, 217, 339, 388 marked doubtful.
- `check_dates.py` checks indictions and more papal regnal years. Year styles from Stipišić (1991).
- Splitter handles a misread Summarium heading and several lost numbers in a row; new document flag
  `scan_page_cut_off`. Site shows volume and number and periods over the whole range.
- Dates checked against the charters' own dating clauses (new `pipeline/check_dates.py`). Six dates
  printed wrongly in the edition are corrected (nos. 121, 155, 163, 374, 411, 418); five are marked
  doubtful. New `data/manual/date_checks.csv`, table `date_check`; shown on the charter page.
- Links to Hungaricana images for 51 charters (new `data/manual/charter_images.csv`, table
  `charter_image`), shown on the charter page. Links only.
- No. 152 recovered (the splitter missed a bracketed date line); 475 charters.
- Footnotes, sheet marks, source notes and summaries filed in the wrong field are moved
  (`field_moves.csv`); lost passages of nos. 80, 452, 469, 470 transcribed (`field_text.csv`).
  Every charter now has a source note. English summaries now cover all 475.
- `validate.py` reads the edition's Summarium only in sequence. `DL` numbers parsed more widely (50).
- `CLAUDE.md`: rules on Hungaricana and on dates, and the problems to check in each new volume.
- Second pass over the page images: the strong doubts on common words (1,862 words, 533 changed).
  Strong flags fell from 3,518 to 1,665, nearly all in the Cyrillic charters.
- Place name in nos. 273, 367, 393, 462 is printed "Rači" (was read "Raci"); English "Rača".
- Dates fixed (`document_overrides.csv`): nos. 73 and 142 had no day; nos. 179, 197, 242, 268
  (date ranges) mixed the first year with the last day and month.
- Doubtful and broken-looking words of Vol. VIII read against the page images: about 5,000 checked,
  about 3,000 differ from the raw OCR (`ocr_corrections_vol08.csv`, rule `checked_on_scan`).
- New `pipeline/scan_check.py` (word cut-outs from the scan, and recording of readings).
- `02_build_db.py` keeps flag positions right when a correction splits or joins words.
- English summaries, place quotations and boundary-walk quotations updated to the corrected text.
- Boundary walks: readings revised from the literature (no. 135 *ilex* = Turkey oak, no. 10 *iula* = walnut).
- Literature cited on charter pages (`literature.csv`, `charter_literature.csv`).
- Tried no. 267 on a modern map, then removed it: walks stay as schemas. Points kept in `walk_points.csv`.
- Charter page split into tabs: Charter, Boundary walk (where there is one), Places, Details. Full page width.
- Added boundary walks for nos. 106, 135, 210, 267 and 327 (diagonal legs now supported).
- Website in Croatian and English (`web/js/i18n.js`) with a theme choice (auto, light, dark).
- Added 467 machine English summaries (`data/manual/summaries_en_vol08.csv`), Croatian place and
  landmark names; schema: `place.name_hr`, `boundary_step.landmark_hr`, `note_hr`.
- Fixed seven summary misreadings after checking the scans (nos. 2, 28, 98, 130, 264, 463, 475).
- Script and style links carry a version tag, so browsers load rebuilt files.
- Added places mentioned in the summaries (`data/manual/place_mentions.csv`, `places.csv`), a
  "Places" switch on the map, a Compare page and a boundary walk diagram for no. 10.
- Schema: `place_mention`, `boundary_step`, `place.precision`. `validate.py` checks quotations.
- Fixed three place names in summaries after checking the scans (nos. 106, 287, 364).
- Removed Engel data from the website (map layer, place notes, `--public` flag); it stays in the database.
- Added the website (`web/`): map, charts, charter search and charter pages, built into `web/site/`.
- Added base map scripts (Natural Earth, AWS Terrain Tiles), `web/geo.json`, `web/img/`.
- Added `pipeline/classify.py` (issuer, action, original/copy, archive, editions; all unreviewed).
- Added `pipeline/engel.py`: 4,431 Slavonian Engel settlements, 633 placed (local only).
- Added `data/manual/document_overrides.csv` (7 dates checked on the scans) and 22 more places.
- Schema: `classification` and `engel_settlement` tables.
- Added `docs/roadmap.md`.
- Added `pipeline/flag_uncertain.py`, `data/review/uncertain_vol08.csv` and `docs/review.md`.
- Schema: `text_flag` table and `v_document_quality` view.
- Added `data/manual/review_decisions.csv` for confirmed, fixed or unreadable items.
- Added `pipeline/ocr_correct.py` and `data/manual/ocr_corrections_vol08.csv` (2,176 corrections).
- `pipeline/02_build_db.py` applies accepted corrections; raw `data/documents/` is unchanged.
- Added the Tesseract `lat` model (tessdata_best) to `tools/tessdata/` (local only).
- Added `pipeline/ocr_check.py` and `data/review/ocr_vol08*.csv`: second-OCR comparison.
- `CLAUDE.md`: text quality is always checked with OCR.
- Added `pipeline/01_split.py`: splits a CDC volume into documents.
- Added `pipeline/02_build_db.py` and `db/schema.sql`: SQLite with full-text search.
- Added `pipeline/validate.py`: numbering, date order and Summarium checks.
- Added `data/documents/cdc_vol08.jsonl` (474 documents).
- Added `data/manual/issue_places.csv` (30 places of issue, unreviewed).
- Added `docs/architecture.md`, `docs/diary.md`, `CLAUDE.md`.
- `.gitignore`: ignore `sources/` and `db/*.sqlite`.
