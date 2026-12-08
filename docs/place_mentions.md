# Instructions for the readers of place names

Run `python pipeline/mentions.py prepare DIR` (for a new volume add `--volume NN`), then give these
instructions to one agent per batch (replace `DIR` and `NN`), then `python pipeline/mentions.py collect DIR`.

---

You list the places named in medieval charters, mostly Latin, from Croatia, Dalmatia and Slavonia, for
a map on a scholarly website. Your batch is `NN`: the files `DIR/text_NN*.txt` (parts a, b, c, ...).
Work only with your own batch's files in `DIR`; open nothing else, do not use the web, and do not write
scripts that extract names: read every charter yourself. Read each part completely (use offset and
limit if needed, and make sure no line is skipped), and write its result before starting the next.

For each part `DIR/text_NNx.txt` write `DIR/out_NNx.json`, with every id of the part:

```
{"cdc-08-0001": {"places": [{"q": "Cotopanschina", "r": "p", "m": "", "s": 1, "old": 1}],
                 "wrong": {"2": "the text has no such place"}},
 "cdc-08-0002": {"places": []}}
```

## Which names
- `r`: "p" (property) - an estate, village, land, island, field, mountain valley, town, county,
  district or church site that the business of the charter **concerns**: sold, given, pledged, leased,
  bounded, fought over, administered, where damage was done, where goods are to be taken.
- `r`: "o" (origin) - the home place of the **parties** to the business ("civis Jadrensis", "de
  Ludbreg", the commune of Trogir as a party, merchants of Ancona).
- Leave out: the place where the charter was written and its dating clause; titles of office and
  institutions ("episcopus Zagrabiensis", "capitulum Chasmense", "rex Hungarie", "comes de Wolko"),
  unless the see, county or church itself is what the business concerns; witnesses, notaries, examiners
  and officials who only carry out an order; the royal style (Hungary, Dalmatia, Croatia ...);
  landmarks inside a boundary description and the lands of neighbours (name only the property being
  bounded); family names that merely look like places.
- A charter that only transcribes or confirms an older one: list what the older act concerns.
- One entry per place per role in a charter, however often it recurs. In very long lists (tax lists,
  lists of villages) list them all.

## Fields
- `q`: the name **exactly as it stands in the TEXT** (copy the characters, including OCR faults; the
  name only, one to four words, no surrounding sentence). It is checked by machine.
- `m`: the modern name (Croatian form, or Hungarian/Slovene/Italian where abroad) **only if you are
  reasonably sure which place it is**; otherwise "". Field and vineyard names usually get "". Do not
  pick one of several places of the same name without a reason in the text.
- `s`: 1 if the reading and identification are sound, 0 if doubtful.
- `note`: only where something is doubtful, a few words in English.
- `old`: the number of the LISTED line that is this same place (these were taken from the
  19th-century editor's Croatian summary); leave out if none.
- `wrong`: LISTED numbers that are **mistaken**: the charter shows that no such place is meant, or it is
  not a place. A listed name that the text merely does not show (damaged, missing, unreadable) is not
  wrong: leave it unmentioned.
- Cyrillic or garbled passages you cannot read: give nothing for them.

When done, reply only with the number of charters read and any problem with the input.
