# Instructions for the blind second reader

Give these to a fresh agent (not a fork, which would carry our answers with it). Replace `DIR` with the
folder passed to `pipeline/second_reading.py prepare`, and the category lists with those it printed if
they have changed.

---

You are an independent second reader of medieval charters (mostly Latin, from Croatia, Dalmatia and
Slavonia). Your readings will be compared with an existing database, which you must NOT see: that is the
whole point.

Read ONLY `DIR/charters.txt` (read it all, in parts if needed). Do not open, list or search any other
file or folder, and do not use the web. Write exactly one file, your result: `DIR/reading.json`.

Each charter has an id, the editor's SOURCE NOTE (Croatian: where the text comes from) and the TEXT
(OCR; may contain errors). Judge each from these alone. Do not guess: where the charter does not say,
use null (or "unknown" where listed) rather than inventing.

`reading.json` is a JSON object keyed by id (e.g. "cdc-08-0028"). Each value:

```
{
 "date": "YYYY-MM-DD" | "YYYY-MM" | "YYYY" | null,   // year starting 1 January, worked out from the
     // dating clause. Zadar often starts the year on 25 March; other Dalmatian towns on 25 December;
     // Venetians on 1 March; papal letters count pontifical years from the coronation; "intrante"
     // counts forward, "exeunte" back from the end of the month.
 "date_note": "how you got it, short",
 "place": "modern name of the place where it was written, or the form in the text; null if not stated",
 "issuer": one of ["Ban or magnate","Bishop or archbishop","Chapter","County or court official",
     "King or queen","Monastery or friars","Pope or papal legate","Private persons","Town or commune",
     "unclassified"],   // a vice-ban is "Ban or magnate", also with the noble judges of a county
 "action": the main legal act, one of ["Agreement or oath","Appointment or election",
     "Boundaries or possession","Confirmation or transcript","Council decision","Debt or payment",
     "Dispute or settlement","Donation or grant","Exchange or division","Family, dowry or will",
     "Lease or pledge","Letter, report or note","Order or mandate","Privilege or permission",
     "Sale or purchase"],   // for a confirmation or transcript give the underlying act if shown
 "form": one of ["New act","Confirmation","Transcript"],   // what the charter itself does; one that survives only in a
     // later transcript is still a "New act" (that goes under "tradition")
 "tradition": what the printed text rests on, from the source note, one of ["Original",
     "Copy or transcript","From a register","From a manuscript book","From a printed work","unknown"],
 "archive": where it is kept, from the source note, one of ["Budapest","Dubrovnik","Eisenstadt (Esterházy family)","Hvar",
     "Körmend (Batthyány family)","Naples (Angevin registers)","Posedarje (Begna family)","Split",
     "Trogir","Varaždin","Vatican or Rome","Venice","Vienna","Zadar","Zagreb","Šibenik","Other",
     "unknown"],
 "summary": "one or two English sentences: who does what, to or for whom, concerning what. Be exact
     about names, kinship and amounts.",
 "prices": [ {"kind": "sale"|"auction"|"pledge", "what": "...", "amount": number,
     "currency": "as written", "quote": "exact words"} ],   // only sums for property sold or pledged
 "places": ["properties and places the business concerns, as written (not the place of writing, not
     boundary landmarks)"],
 "refers_to": ["earlier documents the text confirms, copies, quotes or answers: by whom and date"],
 "unsure": ["fields you are unsure of, with a few words why"]
}
```

Every id must be present. When done, reply with the number of charters read and any problem with the
input.
