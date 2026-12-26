---
name: volume-dates
description: Stage 2 of a volume, and ANY time a charter's date is judged or changed: year styles, Hungaricana, links, prices, newer editions.
---

# Stage 2: dates and apparatus
Tools: `pipeline/build.py` (rebuild and check), `show.py` (look), `manual.py` (edit tables), `page.py` (scan).
`python pipeline/check_dates.py` writes `data/review/dates_volNN.csv`.
A date that is right but that the program misreads (»differs«): recompute it, then a row in `data/manual/dates_read.csv`, result `agrees`, the stored date as
YYYY-MM-DD in the note. Without it the public page shows a false doubt.

## Dates
- **Never trust the edition's date.** Smičiklas's editions can date a charter wrongly. Check every
  date against the charter's own dating clause (`pipeline/check_dates.py`) or an outside source
  (Hungaricana, literature). A corrected date goes in `document_overrides.csv` with the reason; the
  edition's date line stays as printed. A doubtful one is flagged, not silently changed.
- **The year did not start on 1 January everywhere.** Before calling a date wrong or changing a year,
  ask which style the writer used. Store the modern year (from 1 January), keep the date as written,
  and note the style in `date_checks.csv`. Main source: J. Stipišić, *Pomoćne povijesne znanosti u
  teoriji i praksi* (1991), 185–198, in `sources/secondary/STIPIŠIĆ (1991), VII, 275/` (`stipisic1991`
  in `literature.csv`). According to it:
  - Zadar: from 25 March (incarnation, Florentine reckoning, *usus Iadertinus*). 1 January–24 March
    carry the previous year's number. The Pisan reckoning (one year ahead) was probably not used here.
    Venetian and Christmas styles also occur in Zadar.
  - Other Dalmatian towns, and Nin: from 25 December. 25–31 December carry the next year's number.
  - Dubrovnik (some notaries, from the 13th century) and the chapters of northern Croatia: 1 January.
  - Venice, and documents of Venetian governors, counts and captains: from 1 March (*more veneto*).
  - Byzantine style (southern Italy, Orthodox lands): from 1 September.
  - Indiction changes: Zadar 24 September; other Dalmatian towns 25 December (or 1 January);
    Greek 1 September. Cycle number = (year + 3) mod 15, with 0 read as 15.
  - Popes and the Hungarian-Croatian kings count regnal years from the coronation.
    But King Louis I's chancery counted calendar years (1342 = 1): so in 28 of 30 charters of 1 January – 20 July in
    Vols XI–XV with a regnal year (project's own count, 2026-12-24; not so XIII/66, XIV/221). Do not doubt a date for that.
  - Days: Roman calendar, or *mos Bononiensis* in Dalmatian notarial acts to the early 14th century
    (*intrante* counts forwards, *exeunte* back from the month's end). Dating by feasts and *feria* is
    northern Croatian; St George is 24 April in Zagreb and Hungary; *quindene* is the 15th day.

  The book does not say what the royal chancery, bans or magnates did at Christmas: flag those.
  Also useful: https://en.wikipedia.org/wiki/More_veneto , .../Florentine_calendar , .../Pisan_calendar.
- **Royal charters 1382–1438:** run `python -I pipeline/itinerary.py check --volume NN` and compare place and day with the royal itinerary
  (`engeltoth2005`). Read the footnote on the printed page: the authors correct some charters of the CDC. The great chancery could stay in
  Buda while the king travelled, so a different place alone does not make a date wrong.
- **Office-holders and itineraries** (user, 2026-12-25): the series *Subsidia ad historiam medii aevi Hungariae inquirendam*,
  https://library.hungaricana.hu/en/collection/mltk_mol_egyedi_kiadvanyok_sub_ad_hist_medii_aevi_hung_inq/ . Contents of all 16
  looked at 2026-12-25 (not read through). Use: **1** royal itineraries 1382–1438 (`itinerary.py`); **4** provosts 1387–1437
  (`ctoth2013`: Zagreb p. 74, Čazma 30, Požega 57, Bosnia/Đakovo 24, Kő 63, Titel 64, Pécs 55; viewer page = printed + 1);
  **6** land counts of Križevci (local copy, `halaszmiljan2014`). When such a person dates or witnesses a charter: **5** palatines
  to 1342 (corrections to the list of palatines and deputies, p. 259 on), **9** Esztergom 1100–1543 (corrections in **13**), **10** Nitra
  1111–1526, **11** Bač, Kalocsa, Titel 1100–1529, **12** Bratislava 1204–1462, **16** Vác 1200–1543. Not for the CDC: 2 (from 1458), 3, 7, 8 (15th c.), 14, 15
  (family archives in Hungary). **For every volume** run `python -I pipeline/officeholders.py --volume NN`, compare the persons it finds with
  the book, cite the book where it fits or corrects (`ctoth2013`, `ctoth2019esztergom`, `ctoth2019kalocsa`, `szocs2014`), and note what does
  not. VIII–XVIII were done 2026-12-25; I–VII and the Supplementa come with their stage 2. Read pages in the browser (`?pg=N&layout=s`, page text). Whatever is used is cited.
- **Papal letters give no ordinal number.** Check that a pope of that name could have been at the
  place of issue in that regnal year (VIII/426: John XXIII, 1413, not John XXII, 1319).
- For Vols. IV and V: Matijević (1937, `matijevic1937`, in `sources/secondary/`) redates IV/198 to
  25 March 1276 (Innocent V), IV/259 to 4 July 1356 (Innocent VI), and holds V/640 (25 June 1259)
  to be a misdated copy of V/675 (1260). Our copy stops at p. 20; pp. 21–26 are missing.
- **Vols. I–VII:** before stage 2 of each, read »Leads from the Supplementa« in `docs/review.md`: datings that Supplementa I–II give for them. Leads only; check each (user, 2026-12-25).
- Hungaricana images may not be republished without the National Archives' permission:
  store and show links only.

**Dates**
- Look for the same document printed twice under different years (nos. 155/208, 163/209, 374/412):
  one of the dates is wrong.
- Papal letters: check the regnal year against the pope (nos. 411, 418).
- Compare each stored year, month and day with its date line. Date ranges are stored by the starting
  date. Overrides go in `document_overrides.csv`.

- The splitter can drop or misread the day when the date line lacks a full stop: compare every stored
  year, month and day with the date line by program, not by eye.
- A cited date is a second witness: check every link's date against its target.
- `check_dates.py` does not count »N-th day of the term / congregation / octave« (»sedecimo die termini prenotati«): it
  reports only the year. Find the term in the text and count it yourself, the term day being day 1 (XIII/362: 16th day of the
  octave of Epiphany = 28 January, as the edition). The edition miscounted XIII/101, 399 and 419,
  XI/220, XII/94, 120, 146, 167, 210, 308 and 408, XIV/96, 111, 197, 300, 319 and 390, XV/16, 165 and 262, XVI/65, 208, 209, 229, 317 and 322, XVII/85, XVIII/6, 77 and 313. »octaui diei octauarum« is the eighth day of the octave (XVI/317), not the octave. Mid-Lent (»dies medii quadragesime«) is the Wednesday before Laetare, not the Sunday.
- St Thomas »bishop and martyr« is Becket (29 December), not the Apostle (21 December): XVI/201 and 202.
- St Helen (»Elene regine«) is 22 May, not February (XVII/6), and St Dominic 5 August, not 4 (X/202, XVII/275 and 426): the National Archives agree.
- An indiction that does not fit the year in a Zadar act: compare who is count of Zadar, or that the post is vacant, with the dated acts around it (XVII/204, 270, 308).
- Heading and text of the edition disagree on a numeral: either can be the misprint (XVI/360: the heading was right). Look for the archive's abstract first.
- Compare letters by their text for double printings, also under different months: XIV/391 and 406, 156 and 218, 226 and 227, XV/165 and 167.

## Hungaricana, links, prices, newer editions
- **Always look for the charter on Hungaricana** (https://archives.hungaricana.hu/en/charters/),
  the Hungarian archives' database of medieval charters. Where images of the original or a copy
  exist, save the links (`data/manual/charter_images.csv`) and check the text against the charter
  when it is in doubt. Do this for every volume.
  The site refuses automated bulk lookups (403 on 2026-12-07): do not disguise or reroute requests;
  look charters up a few at a time in the browser. Catalogue dates there can be wrong too.
  Search URL: `https://archives.hungaricana.hu/en/charters/search/results/?query=33741`; a number below 2000 is read
  as a year, so search it as `?query=JELZ%3D(497)` (»Reference code«). A date works too (`?query=1379-07-11`): use it for charters without
  a DL number. The Janković pieces of the National Museum are mostly in the Šibenik fond (Q 261, DL 50028–50041). A DL can hold several records: take the one
  whose date and issuer fit, and compare its old signature with the edition's when they differ.

- Candidates: `python pipeline/links.py suggest --volume NN` lists the dates cited in summaries, source notes and footnotes
  with the charters stored under them; run it for the earlier volumes too (`--all`) to catch references into the new years.
- **Links between charters and sale prices are always covered, for every volume,** including those
  already processed. Record confirmations, transcripts, quotations, replies to orders, cross-references
  and double printings in `data/manual/charter_links.csv`; sale prices (and pledge sums) in
  `data/manual/prices.csv`. When a volume is added, go back over the earlier ones: citations that
  pointed outside the books may now have a target. A cited date that differs from the charter's own
  is a date to check. Doubts are marked, as everywhere.
- **A newer edition replaces the Codex diplomaticus text.** Where a later edition prints the same
  charter (Halász–Miljan 2014, Popić–Bećir 2023, others), take its text, date and readings, and list
  every edition used. Record it in `data/manual/editions.csv` with the text in
  `data/manual/edition_texts/<id>.txt`; compare the copied text with an OCR reading of its pages.
  For every volume and every new book in `sources/`, search for charters printed again. The CDC text
  stays in the database (`original_cdc`). Check that quotations still match (`validate.py`).
  The user has permission to reproduce them on condition that each is referenced (2026-12-08): keep
  `edition_texts/README.md` and the page's "Editions used" complete for every text added.

## When done
Write the result and what is still open under "Dates and apparatus" in the book's file in `docs/volumes/`, so the next stage can
start in a fresh session. Tell the user to start it with `/clear`.
