# Reviewing uncertain text

Every doubtful or only machine-confirmed item is listed in `data/review/uncertain_volNN.csv`
and loaded into the `text_flag` table. That file is regenerated; **do not edit it**.

- `level = high`: neither OCR reading supports the word, it has foreign letters, or the whole
  document is in doubt.
- `level = low`: one of two readings disagrees, or a rule corrected it and nobody has confirmed it.
- A word without a flag is *not* proven right. All readings can share the same error.

## Recording a decision
Add a row to `data/manual/review_decisions.csv`, then run `python pipeline/02_build_db.py`.

| Column | Value |
|---|---|
| `id`, `field`, `position` | copy from the flag |
| `reason` | needed only for `field = document` (copy it, leave `position` empty) |
| `decision` | `confirmed` (current text is right), `fixed`, or `unreadable` |
| `new` | the right word, only for `fixed` |
| `note` | anything worth remembering |

To undo a wrong rule correction, use `fixed` and put the raw word in `new`.

## Useful queries
```sql
-- worst documents first
SELECT * FROM v_document_quality ORDER BY open_high DESC;
-- everything open in one charter, with the page to look at
SELECT * FROM text_flag WHERE document_id = 'cdc-08-0010' AND status = 'open';
```

## Known gaps to fix
Logged 2026-12-07, not yet fixed. Fix in the splitter or in `data/manual/`, not in `data/documents/`.

| Charter | Problem | Where to look |
|---|---|---|
| Vol. VIII no. 80 (`cdc-08-0080`) | No summary, text or source note. The splitter put the date line and summary (and possibly the rest, 420 characters in all) into the footnotes. | PDF page 94 (printed p. 84). Open flags on the charter. |
| Vol. VIII no. 152 | No record at all. It may be inside no. 151. | PDF pages 169-171 (nos. 151 to 153). Open flag `number_152_missing_may_be_inside` on `cdc-08-0151`. |
| Vol. VIII nos. 4, 160, 161, 274, 292, 469 | No summary recognised, so no translation either. No. 160's summary is at the start of its text. | The scan. |
| Vol. VIII no. 28 | "Zadru." from the summary is still at the start of the Latin text (the summary is fixed). | PDF page of the charter. |
| Several summaries (nos. 1, 12, 40, 44, 49, 129, 428, 453) | Break off in mid-sentence. | The scan. |

## Places mentioned and boundary walks
- `data/manual/place_mentions.csv`: listed by hand from the Croatian summaries. `certainty` is
  `unreviewed` or `doubtful`; an empty `place_id` means the name is not identified. To review one,
  correct the row and set `confirmed`.
- `data/manual/places.csv`: positions, none reviewed. `area` marks counties, islands and the like.
- `data/manual/boundary_walks.csv`: nos. 10, 106, 135, 210, 267, 327. English landmark names are machine-made; several
  tree names are readings of mine (`note` column).
- `pipeline/validate.py` reports any quotation no longer found in the text.
| Vol. VIII no. 210 | A footnote ("1 U rukopisu pogrešno: oppressi.") sits inside the Latin text, in the boundary description. | PDF page 261 onwards. |

## English summaries
`data/manual/summaries_en_vol08.csv`: machine translations of the editor's Croatian summaries,
all unreviewed. The `doubt` column becomes an open flag (field `translation_en`) and shows on the
charter page. To correct one, edit the row. `validate.py` lists rows whose Croatian has changed.

Usage kept consistent: ban = ban; župan = župan; županija = county; knez = count; kaptol = chapter;
glasonoša (of a court) = messenger of the court; libra = pound; marka = mark; gonjaj = gonjaj;
predij, predijalac = praedium, praedialist; kmet = serf; dužd = doge; patrijarha gradski =
patriarch of Grado; Mala braća = Friars Minor. Personal names keep their Croatian forms, except
popes and monarchs.

## Not covered yet
- Footnotes are not compared with a second reading.
- Place coordinates carry their own mark (`place.certainty`).
