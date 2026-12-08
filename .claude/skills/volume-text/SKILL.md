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

## Checks every new volume gets (learned rechecking VIII and IX)
In this order, after splitting and before anything is built on the text:
1. **Notes inside charter texts.** Searching for a few phrases is not enough. Also search the Latin
   texts for Croatian words and letters (mjesto, ima, nema, riječ, listina, rukopis, č ć š ž đ),
   for other editions (Theiner, Farlati, Mon. Vat.) and ditto marks („ „). Footnotes often split a
   word: rejoin it (`at=join`). Keep the editor's own remarks printed in brackets, "(Vidi listinu…)".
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
