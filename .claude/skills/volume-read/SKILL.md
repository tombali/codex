---
name: volume-read
description: Stage 3 of a volume: summaries, places named, issuer and type of act, from the charter texts.
---

# Stage 3: readings
Tools: `pipeline/build.py` (rebuild and check), `show.py` (look), `manual.py` (edit tables), `page.py` (scan).

## One reading of each charter
```
python pipeline/reading.py prepare DIR --volume NN      # DIR in a temporary folder
  one `charter-reader` agent per batch, told only DIR and NN (the user agreed; say the rough cost first)
python pipeline/reading.py collect DIR                  # summaries, places, issuer and act
```
Then check `DIR/to_check.json` (sums for `prices.csv`, cited documents for `charter_links.csv`), the places
`collect` reports as wrong or not found, and do the charters from newer editions by hand.
`summaries.py` and `mentions.py` are for redoing one of the two alone.

## Identifying the new names
`python pipeline/gazetteer.py open|suggest --volume NN`, then `osm`, `add`, `link` (`--engel` cites him) or
`links FILE` for many at once. `suggest` stops if the populus list or Engel's settlements are missing: fetch them, do not work round it.

## Categories
- The `issuer` and `action` rules in `classify.py` are only a first guess. `reading.py collect` records the
  readers' issuer and act in `classification_overrides.csv` (method `machine`) wherever they differ, so the
  summaries need no second full pass for them.
- Settle by hand, from the Latin opening ("Capitulum…", "Karolus… rex", a notary's invocation) and the
  summary: values `collect` reports as not listed, charters the readers left "unclassified", charters taken
  from newer editions, and acts that disagree with `prices.csv`.
- When changing a rule, match word stems from the start of the word (one once read "biskupu" as a purchase).

- Settled for all volumes (user, 2026-12-25): a vice-ban as issuer is »Ban or magnate«, also when he sits as count with the noble judges; *iobagiones castri* are
  »castle warriors« / »gradski jobagioni«, not serfs.

## Categories and translations
- For every new volume: check what `classify.py` makes of the source notes (unknowns), read the
  confirmations and transcripts, and record form and underlying act. The readers often leave the act at
  »Confirmation or transcript« (Vol. XII: 69 of 79, found in stage 4): list the volume's confirmations and
  transcripts with that act beside their summaries and set the underlying act wherever the summary shows it;
  keep »Confirmation or transcript« only where the inserted text is not printed or not described.
- The editor's summaries can be vague or wrong. Where a published translation or regest exists
  (N. Klaić 1972; Halász–Miljan 2014; others in `sources/secondary/`), compare it and note doubts.

## Summaries
- Write each summary from the charter's own text, not by translating the editor's regest. **English
  first, then Croatian** from the checked English.
- Exception: a charter taken from a newer edition keeps that edition's summary, where it gives one.
- The editor's regest stays in the database as printed. Summaries are labelled `machine`, unreviewed.
- `validate.py` lists summaries that are missing or whose charter text has changed since: write those
  again (`summaries.py prepare DIR`, agents with `docs/summaries.md`, `collect DIR`).
- Say who does what, to or for whom, about what, with sums. Do not add what the text does not say;
  where it is damaged, unreadable or only a note, say less and record the doubt.
- Where the editor's regest disagrees with the text, note it in the doubt column.

## Places and people
- Where an identification is unsure, also check Engel (table `engel_settlement`; it has no
  coordinates; cite it when used) and the populus place list
  (`sources/secondary/populus/place_authority.csv`, from github.com/tombali/populus-early-modern-croatia;
  `gazetteer.py suggest` reads it; it also has coordinates).
- Places named are read from the charter text, not the editor's regest, for every new volume.
- Places of writing of royal charters 1382–1438: `python -I pipeline/itinerary.py at DATE` (cite `engeltoth2005`).
- Places of writing the printed form does not settle go in `issue_place_ids.csv`, with certainty and
  the reason. A name match alone is `doubtful`; field names stay unidentified.
- People (`persons.csv`, `person_mentions.csv`, pilot so far): quote the words of the text; one name is
  not one person.

## When done
Write the result and what is still open under "Readings" in the book's file in `docs/volumes/`, so the next stage can
start in a fresh session. Tell the user to start it with `/clear`.
