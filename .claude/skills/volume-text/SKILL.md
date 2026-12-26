---
name: volume-text
description: Stage 1 of a volume: split the PDF, check the OCR, clean the charter texts, read doubtful words on the scan.
---

# Stage 1: text
Tools: `pipeline/build.py` (rebuild and check), `show.py` (look), `manual.py` (edit tables), `page.py` (scan).

## Steps
```
python pipeline/01_split.py NN PDF
python pipeline/ocr_correct.py NN PDF
python pipeline/flag_uncertain.py NN PDF
python pipeline/build.py --no-web
python pipeline/ocr_check.py NN PDF
```
Then `python pipeline/text_checks.py --volume NN` (`--show CHECK` for every hit), and the checks below, in order.

## Rules
- **Always check text quality with OCR.** Every volume (or other source text) gets
  `pipeline/ocr_check.py` before its text is used, translated or published. Report the result.
- Words read on the page image are recorded with `pipeline/scan_check.py` (rule `checked_on_scan`).
  After text changes run `validate.py`: quotations and summaries must still match.

## Processing a new volume: problems met in Vol. VIII
Check each of these before the text is used. Corrections go in `data/manual/`, never in the jsonl.

**Splitting into documents**
- A number missing from the sequence is usually merged into the previous document (no. 152: the date
  line began with a bracket).
- Source notes not set in italics by the OCR layer stay at the end of the charter text.
- Footnotes and printer's sheet marks ("COD. DIPL. VIII. 26") get caught inside texts at page breaks,
  often splitting a word. Search the texts for them; no flag catches this.
- Small print is taken for footnotes, so whole notices or letters can vanish (nos. 80, 469, 470).
- Date lines running to two lines leave the end of the date and the summary inside the text.
- Move passages with `field_moves.csv`; transcribe lost ones in `field_text.csv`.

**OCR**
- Typical misreadings: decern/decem, Nicoiao/Nicolao, hie/hic, tarn/tam, long lists of Latin c/e and
  rn/m confusions, Cyrillic letters that look Latin, crosses read as "f", and italic digits (3/8,
  5/6, 9/0) in dates, archive and page numbers.
- Both OCR readings can agree and still be wrong: read doubtful words on the page image
  (`scan_check.py`, `--all-high` includes common words).
- The volume's Summarium is itself misread (164 as 464): take its entries only in sequence.
- Cyrillic and Glagolitic text is unreliable. Leave it flagged for later; do not publish it as checked.

**Lost text**
- A page foot with a short footnote can take the whole passage above it for footnotes (VIII/285,
  IX/164). `validate.py` lists footnotes with a run of Latin: look at each page.

**After any change to the text**
- Word positions matter: corrections are tied to the raw word index. If the splitter changes, carry
  the rows of `ocr_corrections` to their new places before rerunning `ocr_correct.py`.
- Run `validate.py`; update quotations and summaries it reports.

## Problems added by Vol. IX
- The Summarium heading can be misread so badly that the splitter does not find it.
- Several numbers can be lost in a row; check that the highest number and the count agree.
- A scanned page can be cut off at the margin (page 350): look for pages narrower than the rest.
- Footnotes of one charter can continue inside the text of the next (nos. 106/107).
- Search texts for words of the editor's apparatus ("Original u", "Na hrptu", "Farlat", "Mjesto:").
- A DL number can be misread or misprinted: the archive record's date must fit.
- The OCR layer can render Cyrillic or Glagolitic as Latin letters, so it is not detected. Look for
  it on the word sheets and list those charters in `data/manual/non_latin.csv`.
- `scan_check.py` skips common words and bare numbers (years, DL and page numbers) unless run with
  `--all-high`. After corrections, `field_moves.csv` start phrases may no longer match.
- On Hungaricana the reference-code search takes several bare numbers at once: `JELZ=(2061 OR 309)`.

## Problems added by Vol. X
- The PDF may be saved under another name (`cdc-vol10_…`): rename it to `cdc_volNN_…`, the scripts look
  for that. Add the volume to `VOLUMES` in `02_build_db.py` before the first build.
- A number and its date line can both be lost (X/295: "1§38, 27, j-úUj«."): the splitter now cuts at a
  short line shaped like a date with an italic summary under it, only where the strict heading fails.
  Put the date read on the scan in `document_overrides.csv` and drop the garbled line.
- Whole source notes are often left at the end of the text (46 in X), or read as footnotes because of
  their small print (also only their last words: "no. 149."). A charter with no source note has it
  somewhere else: look in its text and footnotes.
- Field-move start phrases match the text after the OCR corrections (и is already u).
- Sheet marks in footnotes are left; only those inside texts are dropped.
- Make the scan sheets after the notes are moved, and read them in one go: about 9,000 words took ten
  agents with ~14 sheets each. Give each agent the exact words as a list (`index_FIELD.json`): the sheet font
  hides đ/d and accents. Before `record`, check the answers: a word broken at a line end is stored joined
  (drop the hyphen), and a word split over two sheets of different batches has to be joined by hand.
  A reading may hold a space (two printed words in one token).
- After `scan_check.py record`, rerun `flag_uncertain.py` (the flags are cleared there, not by the build),
  then the build: `field_moves.csv` start phrases written on the old text stop matching ("1 Pisano" is now
  "¹ Pisano"). Update them to the corrected words.
- Date line and summary can be left at the head of the text with `date_text` empty (7 in X): look at the
  `parser:no_date_line` and `no_regest` flags; move them and put the date in `document_overrides.csv`.
  Bold 3 is read as 8 (1833, 1883 for 1333). Close the parser flags in `review_decisions.csv`.

## Problems added by Vol. XI
- An upper-case heading (»DODATAK«) can stop the split early; a blank page can carry a hidden text layer that repeats
  another page (`BLANK_PAGES`); a date line can start with a bracketed year »(1349), 20. septembra.«.
- A `field_moves.csv` pair is »move out« first, then »resume«: a resume row placed before its footnote row sends the
  rest of the text to the footnotes (`validate.py` then lists »footnotes with a run of Latin«).
- `scan_check.py record` turns Cyrillic look-alike letters into Latin when nothing else in the word is Cyrillic: in
  Cyrillic texts, check the stored readings (се, су) against the answers.
- When a reader gives a whole word that the moves also join (`at=join`), drop the join.
- Footnote readings are applied by the build (since XI); a field-move phrase in footnotes is matched on the corrected words.

## Problems added by Vol. XII
- Charter numbers printed or OCR'd at body size (8.5–10.5 pt) and a smaller Summarium heading (15.7 pt): from XII the
  splitter takes a centred small number only when it is one of the next five (`SMALL_NUMBERS_FROM`); a heading missing
  from the text layer goes in `LOST_HEADINGS` (read on the scan).
- OCR line sizes are noisy (8.7–11 pt for body lines on one page): from XII footnotes are only the run of small lines that
  ends a page. Otherwise an italic remark low on a page takes the rest of the page to the footnotes.
- The year of a dating clause set with superscripts (»M°CCC°L° tercio«) is read as a separate line and interleaved with
  the words after it (»confes0 C C C ° L ° secundo. soris, anno domini M«): search for `\S*0 (C ?){2,3}` and record the
  clause read on the scan (an empty reading deletes a word).
- A remark in lower case (»(slijedi obično …:)«) or without its closing bracket in print is not taken out by the build.
- The page can print a year without its first digit (»352«): date by hand and note it.
- Scan sheets: readers answer half a divided word (»comparen-«) when the rest is not shown: turn these into »?« before
  `record`; and two fragments of one word can each get the whole word in different batches: search the texts for doubled
  words after recording. Words not found on the scan get a second round of sheets after `record` (only unread words come).
- A reading is recorded as `checked_on_scan` only when that word was seen on the page; a pattern seen on a few
  (Q for Ç) goes to the scan sheets for the rest.

## Problems added by Vol. XIII
- The text layer can give footnotes the body's size (XIII: 9.9 pt on most pages). Look at the sizes on a few footnote pages
  before trusting the split; from XIII (`FOOTNOTE_MARKS_FROM`) a line opening with a footnote mark after a gap of 16 pt or
  more starts the footnotes. A footnote without its mark stays in the text (350, 355): `text_checks.py` finds it.
- Source notes can open with the remark that ends the text (»(Signum not.)«, »(Slijedi …)«): move them back to the text.
- A new decade needs its number word in `check_dates.py` (»sexagesimo« was missing: every 1360s year read as 1300).
- Scan sheets: when the OCR split one word in two, readers give the whole word to both cells (»per gam.« -> »pergam.
  pergam.«). After `record`, look for neighbouring rows of `ocr_corrections` with the same new reading and blank the second.
- `field_moves.csv` phrases written before the sheets stop matching: write them short (»Original na«, »Na hrptu:«); only
  the last word is matched by its beginning.

## Problems added by Vol. XIV
- The first text line of a page can stand as high as the running head and be dropped with it (162 charters): from XIV the head is told by its
  shape (`HEAD_BY_SHAPE_FROM`). Look for texts that jump at a page break. Numbers or date lines missing from the text layer go in `READ_LINES`.
- A number can be skipped in print (`SKIPPED_NUMBERS`) or printed twice: compare with the Summarium, ask the user about the ID.
- »septuagesimo« was missing in `check_dates.py`: add each decade's number word before the dates are checked (next: »octogesimo«).
- The splitter must be final before the first correction or move is written.
- After the sheets, look once more at marks standing alone (`*`, `'`, a digit) and at the last word of each text: a `*` is a footnote mark
  as often as a speck. A footnote of two words (»Vegetes ?«) hides in a text without any Croatian word in it.
- A half-word answered with its hyphen can be joined to the next word of the text; blank that word.
- The second line of a summary can open the text (335); a whole summary too (257).
- Tell the user the number of words and the likely cost before starting the readers, not after.

## Problems added by Vol. XV
- A new typeface (1934; look whether XVI–XVIII and the Supplementa have it): compare the PDF layer with Tesseract `hrv+eng` and `lat` on two pages
  before splitting. From `SET_OF_1934_FROM` the italic and date lines are taken from Tesseract, so `ocr_check.py` says nothing about them.
- A source note can go on with an endorsement in upright type (»Na hrptu: Pro Martino …«): the splitter finds the note's first line (`NOTE_START`).
- The errata page corrects words, gives missing sources and names double printings: read it before the sheets are closed.
- Half-words: tell the readers one rule for a divided word whose second half has no cell (whole word, and list the cell), or both halves have to be
  joined by hand afterwards. Then search the texts for pairs whose joined form is attested in earlier volumes (»Paul us«).
- Settle every splitter and `ocr_correct.py` change before making the sheets; afterwards the word index is fixed.
- The Tesseract boxes (`sources/ocr/volNN/pNNNN.tsv`) take minutes the first time and are cached; run the `lat` pass in the background meanwhile.

## Checks every new volume gets (learned rechecking VIII and IX)
In this order, after splitting and before anything is built on the text:
1. **Notes inside charter texts.** Searching for a few phrases is not enough. Also search the Latin
   texts for Croatian words and letters (mjesto, ima, nema, riječ, listina, rukopis, č ć š ž đ),
   for other editions (Theiner, Farlati, Mon. Vat.) and ditto marks („ „). Footnotes often split a
   word: rejoin it (`at=join`), also when the mark is stuck to the word ("pote¹ … statis").
   **The editor's remarks do not stay in the charter text** ("(Drugi rukopis.)", "(Signum not.)",
   "(Monogram not.)", "(Slijedi listina … od 5. oktobra 1273.)"). The build takes them out by itself
   (`REMARK` in `02_build_db.py`) and puts each in the footnotes with the words it stood before
   (`— »Ego Michael Blasii …«`). Afterwards search the texts for `rukopis|Signum|Monog|Slijedi`: a remark
   whose bracket OCR garbled (";", "1", none) needs a `field_moves.csv` pair, one stuck to a word a
   `page.py fix` that splits it. A place named only in such a remark gets `source=footnotes` in
   `place_mentions.csv`. Endorsements ("Na hrptu: …") go to the source note.
2. **Search again after fixing,** and do not report the notes as moved out until that search is clean.
3. **Cyrillic and Glagolitic** can be read as Latin letters, also in footnotes and notes on the back.
   Look for them on the word sheets and in `footnotes` and `source_note`; list them in `non_latin.csv`.
4. **Stray diacritics:** a Latin word with č ć š ž đ is usually a speck on the scan.
5. **Read all strong word flags** with `scan_check.py --all-high`: the default skips common words and
   bare numbers, where years and archive numbers hide.
6. **Text that ends mid-sentence** or leaves "(Slijedi…" unclosed has its end in the source note; a
   source note starting in lower case is such a tail. Footnotes can be filed under the next number.
   Ç is read as Q: check capital Q before a, i or u on the page.
7. **Dates the program does not read** (`not_read`) are read by hand. The clause may stand at the
   start (notarial acts) or before the witness list (royal privileges), not at the end of the text.
- Quote counts from the data, and say what was not looked at.

## When done
Write the result and what is still open under "Text" in the book's file in `docs/volumes/`, so the next stage can
start in a fresh session. Tell the user to start it with `/clear`.

## Problems added by Vol. VII
- **Rows of dots are lost.** The edition prints gaps as dots; the text layer often has nothing there, and the text reads on as if whole. Run `print_checks.py dots NN` after the build, look at the
  lines, put the dots in with the word before them. Give the position of that word, not of the phrase searched for; run it again afterwards. A gap at the start of a text goes before word 0.
- **Footnotes go to the wrong charter** when a page holds two: the splitter gives them to the one that begins there. `print_checks.py marks NN` shows a note without a mark next to a mark without a note.
- `print_checks.py split NN` lists words cut in two and rare words one slip from a common one. Most of the latter are misprints of the edition: enlarge before changing.
- The size of the small print can differ from page to page: tell it relative to the body (`RELATIVE_SMALL_PRINT`). Try I–VI with this first.
- Faint italic: summaries and source notes read whole as line strips (about 700 pieces on 8 sheets) instead of some 4,000 word cells. Record the fields that were right as well, or their flags stay open.
- A footnote field given in `field_text.csv` keeps the remarks the build takes out of the text (»(Drugi rukopis)«); do not type them in.
- Letterspaced date lines lose month and day: look for charters with a month in `date_text` and none in the database.

## Problems added by Vol. XVI
- A volume can come in a new layout (1934, 1976): give it rules of its own, tied to that volume, and split the older volumes again to see that nothing changes.
- The splitter mends numerals with superscripts (»CGCm0« -> CCCmo); the scan sheets cannot find these words. Look at them on a contact sheet at the end.
- A word divided over a page break shows only its first half on the sheet: look at the top line of the next page.
- After the sheets, search for words the text layer cut in two (»litter as«): two neighbours, one of them unknown, that together make a known word. Join them when
  both Tesseract readings have the whole word (rule `two_readings`). Search also for stray signs (©, *, ^).
- An erratum not found in the text may itself be misread there (»Sollauonie« for »Scllauonie«): look at the page.
- Reading cost about 200 tokens a word in XVI (3,259 words, 0.64M), more than announced.

## Problems added by Vol. XVII
- The text layer can give the notes the text's size: tell the source note by its opening words or its line pitch, not by size (`note_of_1981`). Charters without a source note show it.
- An errata leaf can be bound inside the volume: the printed page and the PDF page then differ by another number after it.
- The main session can read the sheets itself (45 sheets here); no agents are needed for a clean print. Only cells that differ need an answer. Write the answers to a file at once.
- Join the letterspaced names of the source notes by rule before making the `source_note` sheets: it halved them (1,237 to 617 words).
- Compare the footnote marks in each text with the numbers in its footnotes: a mark without a note means the note is inside the text or the source note, and a lone »?« or `.*` is a lost mark.
- »Izvana:« also opens an endorsement; search for it with »Na poleđini«, »Na dnu«, »Na hrptu«.

## Problems added by Vol. XVIII
- Pages can be missing from the scan: compare the printed page numbers with the PDF pages through the whole volume. The numbers on them go in `LOST_PAGES` (text from the Summarium).
- `join_spaced.py NN [--dry] [--seen]` joins the letterspaced names in the source notes; run it after `ocr_correct.py`, before the sheets.
- `page.py fix` with a one-letter word matches inside other words: give `--pos` and look at the row it writes.
- After the sheets: »©« stands for o (»predict©«); a word can be cut after f (»Bonif acii«, »magnif icis«) and single letters stand before dots (»e t . . .«). The joined word must be seen at
  that place: elsewhere on the page it proves nothing (»rati habitione« is printed so).
- A remark of more than 300 letters, or one opening »(Ovdje slijedi« or »(Na donjem kraju«, is not taken out by the build: give it a `field_moves.csv` pair.
- Read all source notes and printed summaries through once at the end (about 25,000 tokens): 50 errors were left that no flag showed.
