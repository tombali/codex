---
name: new-volume
description: Start or resume the processing of a Codex diplomaticus volume (or other source); says which stage comes next.
---

# A new volume
1. Open `docs/volumes/volNN.md`. If it does not exist, copy `docs/volumes/TEMPLATE.md` to it.
2. Do the first stage that is not marked done, with its skill; one stage in a session.

| Stage | Skill | Result |
|---|---|---|
| 1 Text | `volume-text` | split, OCR checked, notes out of the texts, doubtful words read |
| 2 Dates and apparatus | `volume-dates` | dates checked, Hungaricana, links, prices, newer editions |
| 3 Readings | `volume-read` | summaries, places, categories |
| 4 Verification | `volume-verify` | blind second reading settled |
| 5 Publication | `volume-publish` | site built and looked at, records, commit when asked |

Say the rough cost before starting agents (a volume's reading pass is the large one).
