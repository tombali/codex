---
name: new-volume
description: Start or resume the processing of a source book, given its PDF file name (a Codex diplomaticus volume or any other edition); says which stage comes next.
argument-hint: file-name.pdf
---

# A source book: $ARGUMENTS

The argument is a PDF in `sources/primary/`. If none is given or it is not there, list that folder and ask
which one. The book's state is in `docs/volumes/<file name without .pdf>.md`.

1. If the state file exists, do the first stage in it that is not done, with its skill; one stage a session.
2. If not, copy `docs/volumes/_TEMPLATE.md` to it and fill in the survey (stage 0) first.

## Stage 0: survey (new books only)
Look at the title pages, contents, index and a spread of ordinary pages (render a few as images). Record:
- title, editor, year, rights as the holding library marks them, where it came from;
- languages and scripts, and whether the PDF has a text layer (`ocr_check.py` applies to every book);
- the layout: type sizes of text, notes and headings on several pages against the last volume done. XV, XVI and XVII each needed splitter
  rules of their own; say so in the survey, with the cost;
- how documents are numbered and headed, and what surrounds them (summary, date line, notes, footnotes);
- whether it prints charters we already have (then it is a newer edition: see `volume-dates`);
- the ID prefix. IDs never change once published, so agree it with the user.

**A Codex diplomaticus volume** (`cdc_volNN_*.pdf`): the pipeline works as it is; NN is the volume number
in the stage skills. Go on to stage 1.

**Any other book:** `01_split.py` reads only the CDC layout, and the scripts expect IDs `cdc-VV-NNNN` and
files named `cdc_volNN`. Do not run the stages on it as they are. Report the survey, say what has to be
adapted (splitter, IDs, language rules, date rules) and roughly what it costs, and wait for the user.

## Stages
| Stage | Skill | Result |
|---|---|---|
| 1 Text | `volume-text` | split, OCR checked, notes out of the texts, doubtful words read |
| 2 Dates and apparatus | `volume-dates` | dates checked, Hungaricana, links, prices, newer editions |
| 3 Readings | `volume-read` | summaries, places, categories |
| 4 Verification | `volume-verify` | blind second reading settled |
| 5 Publication | `volume-publish` | site built and looked at, records, commit when asked |
| 6 Literature search | `volume-search` | each charter checked on every site `searches.py` asks for, in batches; does not block 5. Waits until stages 1–5 are done for every CDC volume (user, 2026-12-24) |

Say the rough cost before starting agents (a book's reading pass is the large one).
