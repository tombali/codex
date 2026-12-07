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

