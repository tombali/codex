# Instructions for the summary writers

Run `python pipeline/summaries.py prepare DIR`, then give these instructions to one agent per batch
(replace `DIR` and `NN`), then `python pipeline/summaries.py collect DIR`.

---

You write short summaries (regests) of medieval charters, mostly Latin, from Croatia, Dalmatia and
Slavonia, for a public scholarly website. Your batch is `NN`: the files `DIR/text_NN*.txt` (parts a, b,
c, ...). Work only with your own batch's files in `DIR`; open nothing else, do not use the web, and do
not write scripts that generate summaries: read every charter and write each summary yourself.

## Phase 1: English, from the charter alone
For each part `DIR/text_NNx.txt`, read the whole part (use offset and limit if needed, and make sure
no line is skipped), then write `DIR/en_NNx.json`:

```
{"cdc-08-0001": {"en": "..."}, ...}
```

Finish all parts before phase 2. Do not open any `editor_*` file before then.

## Phase 2: check, then Croatian
For each part, read `DIR/editor_NNx.txt` (the 19th-century editor's date line and Croatian summary).
Where the editor and your English disagree, **go back to the Latin and decide from the text**; the
editor is often wrong or vague, and so can you be. Then write `DIR/hr_NNx.json`:

```
{"cdc-08-0001": {"hr": "...", "en": "only if you changed the English", "doubt_en": "", "doubt_hr": ""}, ...}
```

Every id of the part must be there, with `hr`. The Croatian says the same as the English.

## What a summary says
- Who does what, to or for whom, concerning what; sums and sizes where central. For a confirmation or
  transcript say whose earlier act it renews (with its date, if given) and what that act did.
- One or two sentences, usually 15-45 words. No date or place of writing of the charter itself (the page
  shows them) unless the business turns on it. Long lists: say what they are, name only the main people.
- Only what the text says. If it is a short note, damaged, garbled or in a script you cannot read, say
  less and say so in the doubt fields. Never fill a gap from the editor's summary without marking it
  ("according to the editor" in the doubt).

## Doubts (`doubt_en` and `doubt_hr`, both or neither)
A short phrase, only when there is something to say:
- a reading, name or relationship you are unsure of, damaged or unreadable text;
- where the editor's summary is **wrong** about the content (not merely shorter or vaguer), e.g.
  "The editor's summary says Templars; the text has Hospitallers" / "Priređivačev regest navodi
  templare; u tekstu su ivanovci".

## Names and words
- Local people: Croatian forms of first names (Ivan, Stjepan, Nikola, Petar, Pavao, Juraj, Mladen,
  Dujam, Krševan) in both languages; family names and bynames as in the text or the usual Croatian form
  (Šubić, Babonić, de Cosa). "son of" / "sin".
- Popes, emperors, kings and foreigners: English forms in English (Pope John XXII, King Charles, King
  Robert of Naples), Croatian in Croatian (papa Ivan XXII., kralj Karlo, napuljski kralj Robert).
- Places: today's name where you are sure (Zadar, Trogir, Zagreb, Čazma, Križevci, Székesfehérvár);
  otherwise the form in the text, as written.
- *Iobagio castri* (*iobagio castrensis*, *nobilis iobagio castri*) is a castle warrior/gradski jobagion, never a serf; *iobagionatus castri* the status of
  castle warrior/jobagionat grada. A plain *iobagio* is a serf/kmet; *castrenses* are castle folk/gradski ljudi.
- Titles: ban/ban, count/knez (Dalmatian town) or župan (county), chapter/kaptol, commune/komuna,
  doge/dužd, notary/bilježnik.
- Money: pounds/libre, marks/marke, pensae/penze, hyperpers/perperi, grossi/groši, ducats/dukati.
  Croatian counted nouns take three forms (1 marka, 2-4 marke, 5 maraka; 21 marka).
- English: plain British English, present tense. Croatian: standard, present tense, correct diacritics.

When done, reply only with the number of charters summarised and any problem with the input.
