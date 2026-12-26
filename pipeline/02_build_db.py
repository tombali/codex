"""Rebuild db/codex.sqlite from data/. Stdlib only.

Usage: python pipeline/02_build_db.py
"""
import csv
import json
import re
import sqlite3
from pathlib import Path

import engel
from classify import classify

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "codex.sqlite"
# title, first and last year, rights as marked by the library, address, editors as on the title page (en, hr)
VOLUMES = {
    "cdc-07": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. VII (1909)",
               1290, 1300, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197003",
               "Collected and edited by T. Smičiklas.",
               "Sabrao i uredio T. Smičiklas."),
    "cdc-08": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. VIII (1910)",
               1301, 1320, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197004",
               "Collected and edited by T. Smičiklas.",
               "Sabrao i uredio T. Smičiklas."),
    "cdc-09": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. IX (1911)",
               1321, 1331, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197005",
               "Collected and edited by T. Smičiklas.",
               "Sabrao i uredio T. Smičiklas."),
    "cdc-10": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. X (1912)",
               1332, 1342, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197006",
               "Collected and edited by T. Smičiklas.",
               "Sabrao i uredio T. Smičiklas."),
    "cdc-11": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XI (1913)",
               1342, 1350, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197007",
               "Collected and edited by T. Smičiklas.",
               "Sabrao i uredio T. Smičiklas."),
    "cdc-12": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XII (1914)",
               1351, 1359, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197008",
               "Collected and edited by T. Smičiklas.",
               "Sabrao i uredio T. Smičiklas."),
    "cdc-13": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XIII (1915)",
               1360, 1366, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197009",
               "Collected by T. Smičiklas, edited by Marko Kostrenčić and Emilij Laszowski.",
               "Sabrao T. Smičiklas, uredili Marko Kostrenčić i Emilij Laszowski."),
    "cdc-14": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XIV (1916)",
               1367, 1373, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197010",
               "Collected by T. Smičiklas, edited by Marko Kostrenčić.",
               "Sabrao T. Smičiklas, uredio Marko Kostrenčić."),
    "cdc-15": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XV (1934)",
               1374, 1378, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197011",
               "Collected by T. Smičiklas, edited by Marko Kostrenčić.",
               "Sabrao T. Smičiklas, uredio Marko Kostrenčić."),
    "cdc-16": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XVI (1976)",
               1379, 1385, "In copyright (HAZU DiZbi: InC)",
               "https://dizbi.hazu.hr/?pr=i&id=197012",
               "Collected by T. Smičiklas, edited by Marko Kostrenčić; supplemented, with list of charters and indexes, by Jakov Stipišić and Miljen Šamšalović. Zagreb: JAZU, 1976.",
               "Sabrao T. Smičiklas, uredio Marko Kostrenčić; dopunili, sumarij i indekse izradili Jakov Stipišić i Miljen Šamšalović. Zagreb: JAZU, 1976."),
    "cdc-17": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XVII (1981)",
               1386, 1394, "In copyright (HAZU DiZbi: InC)",
               "https://dizbi.hazu.hr/?pr=i&id=197013",
               "Collected by T. Smičiklas, edited by Stjepan Gunjača; supplemented, with list of charters and indexes, by Jakov Stipišić. Zagreb: JAZU, 1981.",
               "Sabrao T. Smičiklas, uredio Stjepan Gunjača; dopunio, sumarij i indekse izradio Jakov Stipišić. Zagreb: JAZU, 1981."),
    "cdc-18": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. XVIII (1990)",
               1395, 1399, "In copyright (HAZU DiZbi: InC)",
               "https://dizbi.hazu.hr/?pr=i&id=197014",
               "Collected by T. Smičiklas, edited by Duje Rendić-Miočević; supplemented and prepared by Miljen Šamšalović and Vesna Gamulin, Damir Karbić, Zoran Ladić, Mirjana Matijević-Sokol, Rajka Modrić and Jakov Stipišić. Zagreb: JAZU, 1990.",
               "Sabrao T. Smičiklas, uredio Duje Rendić-Miočević; dopunili i priredili Miljen Šamšalović i Vesna Gamulin, Damir Karbić, Zoran Ladić, Mirjana Matijević-Sokol, Rajka Modrić, Jakov Stipišić. Zagreb: JAZU, 1990."),
}
# "M. O. D. L. no. 1971" = Hungarian National Archives, Diplomatic Archive (DL)
DL_NUMBER = re.compile(r"[DĐ]\s?[.,=]?\s?[LId£]\s?[.,*=]{0,2}\s*(?:[Nn][or]|br)?\s?\.?\s*(\d{1,3}\.\d{3}|\d{3,6})")


def corrections():
    """(document, field) -> {word position: (raw word, corrected word)}"""
    found = {}
    for path in sorted((ROOT / "data" / "manual").glob("ocr_corrections_*.csv")):
        with path.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["accept"] == "1":
                    found.setdefault((r["id"], r["field"]), {})[int(r["position"])] = (r["old"], r["new"])
    return found


def decisions():
    """(document, field, position or reason) -> a person's decision."""
    path = ROOT / "data" / "manual" / "review_decisions.csv"
    with path.open(encoding="utf-8-sig", newline="") as f:
        return {(r["id"], r["field"], r["position"] or r["reason"]): r for r in csv.DictReader(f)}


def load_flags(con, decided, moved, where, replaced):
    used = set()

    def place(r):
        """Where a flagged word stands once earlier corrections have split or joined words."""
        if not r["position"]:
            return None
        position = int(r["position"])
        return position + sum(extra for at, extra in moved.get((r["id"], r["field"]), ()) if at < position)
    for path in sorted((ROOT / "data" / "review").glob("uncertain_*.csv")):
        with path.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                key = (r["id"], r["field"], r["position"] or r["reason"])
                d = decided.get(key)
                if d:
                    used.add(key)
                field, position = r["field"], place(r)
                if position is not None and (r["id"], field, position) in where:
                    if where[r["id"], field, position] is None:
                        continue                    # the word was dropped or re-read
                    field, position = where[r["id"], field, position]
                if r["id"] in replaced and field in ("text", "footnotes"):
                    continue                        # the word is no longer shown: a newer edition's text
                con.execute("INSERT INTO text_flag VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                            (r["id"], field, position, r["pdf_page"] or None,
                             r["word"], r["raw_word"], r["reading_general"], r["reading_latin"],
                             r["reason"], r["level"], d["decision"] if d else "open",
                             d["note"] if d else None))
    # decisions about words that were never flagged are applied, but worth knowing
    return len(used), len(decided) - len(used)


FIELD_ORDER = ("date_text", "regest_hr", "text", "source_note", "footnotes")


# The editor's own remarks printed inside a charter text: another hand, the notary's sign, an inserted
# charter left out ("(Drugi rukopis.)", "(Signum not.)", "(Slijedi listina … od 5. oktobra 1273.)").
# OCR reads the brackets as ( { [ and the closing one also as J.
REMARK = re.compile(
    r"(?<!\S)(?:[({\[f]['‘]? ?(?:(?:D\S{1,4}gi|Isti|Treći) rukopis\w*|Signum|Sign\.|Monog\w*|Sigillum|S[lh]\w{2,4}i"
    r"|Sequitur)(?:[^(){}]|\([^(){}]{0,12}\)){0,300}?(?:[)}\]]\S{0,3}|J[.,;:]?)|(?:Drugi|Isti) rukopis\w*\.)(?!\S)")


# »(Vidi listinu od …)«, »(V. listinu …)« in place of a text printed elsewhere: from XV; in VIII–XIV they were left in the text.
SEE_REMARK = re.compile(REMARK.pattern + r"|(?<!\S)\((?:Vidi|V\.) (?:dalje )?listin[^()]{0,250}\)\S{0,2}(?!\S)")
SEE_REMARKS_FROM = 15


def take_remarks(text_words, volume):
    """Take the editor's remarks out of the charter text, in place. Each goes to the footnotes with the
    words it stood before (»…«), so its position is not lost. Returns the footnote words."""
    joined = " ".join(w for _, w in text_words)
    starts = [0]
    for _, w in text_words:
        starts.append(starts[-1] + len(w) + 1)
    out = []
    for m in reversed(list((SEE_REMARK if volume >= SEE_REMARKS_FROM else REMARK).finditer(joined))):
        a, b = starts.index(m.start()), next(i for i, s in enumerate(starts) if s > m.end())
        remark, text_words[a:b] = text_words[a:b], []
        after = [w for _, w in text_words[a:a + 3]]
        anchor = [((None, None), f"— »{' '.join(after)} …«")] if after else []
        out[:0] = remark + anchor
    return out


def rearrange(d, moves, texts, where):
    """Put passages the splitter filed wrongly where they belong (data/manual/field_moves.csv),
    and replace fields transcribed from the page (field_text.csv).
    `where` records, for flags: (id, field, word position) -> new (field, position) or None."""
    words = {f: [((f, i), w) for i, w in enumerate(d[f].split())] for f in FIELD_ORDER}
    before, after = {f: [] for f in FIELD_ORDER}, {f: [] for f in FIELD_ORDER}
    joins = []                      # first words of moved pieces that finish the word before them
    for source in dict.fromkeys(r["from"] for r in moves):
        present, cuts, at = words[source], [], 0
        for r in (r for r in moves if r["from"] == source):
            sought = r["start"].split()
            at = next((i for i in range(at, len(present))
                       if all(i + k < len(present) and (present[i + k][1].startswith(s) if k == len(sought) - 1
                                                        else present[i + k][1] == s)
                              for k, s in enumerate(sought))), None)
            if at is None:
                raise SystemExit(f"field_moves.csv: {d['id']} {source}: {r['start']!r} not found")
            cuts.append((at, r))
            at += 1
        words[source] = present[:cuts[0][0]]
        for (start, r), end in zip(cuts, [c[0] for c in cuts[1:]] + [len(present)]):
            piece, to = present[start:end], r["to"]
            if to == source:
                if r["at"] == "join":       # a word split by a page break, with notes in between
                    (origin, left), (gone, right) = words[source][-1], piece[0]
                    words[source][-1] = (origin, left.rstrip("-1¹*") + right.lstrip("-"))
                    where[(d["id"], *gone)] = None
                    piece = piece[1:]
                words[source] += piece
            elif to == "drop":
                where.update({(d["id"], *origin): None for origin, _ in piece})
            else:                   # a passage moved forward goes to the start, moved back to the end
                forward = FIELD_ORDER.index(source) < FIELD_ORDER.index(to)
                (before if forward or r["at"] == "start" else after)[to].extend(piece)
                if r["at"] == "join":
                    joins.append((to, piece[0][0]))
    for f in FIELD_ORDER:
        words[f] = before[f] + words[f] + after[f]
        for origin in [o for to, o in joins if to == f]:
            i = next(i for i, (o, _) in enumerate(words[f]) if o == origin)
            words[f][i - 1] = (words[f][i - 1][0], words[f][i - 1][1].rstrip("-") + words[f][i][1])
            del words[f][i]
            where[(d["id"], *origin)] = None
    remarks = take_remarks(words["text"], d["volume"])
    words["footnotes"] += remarks
    for f in FIELD_ORDER:
        for i, (origin, _) in enumerate(words[f]):
            if origin != (f, i) and origin[0] is not None:   # (None, None): an anchor added by take_remarks
                where[(d["id"], *origin)] = (f, i)
        d[f] = " ".join(w for _, w in words[f])
    for r in texts:                 # read on the page: the old word flags no longer apply
        old = {(d["id"], *origin): None for origin, _ in words[r["field"]]}
        where.update(old)
        d[r["field"]] = r["body"]
        if r["field"] == "footnotes" and remarks and "rukopis" not in r["body"] and "(S" not in r["body"]:
            # the remarks taken out of the text are not in the printed footnotes: keep them after the transcription
            d["footnotes"] = f"{r['body']} {' '.join(w for _, w in remarks)}".strip()
        if r["field"] == "text":    # a transcribed text gets the same treatment of the editor's remarks
            read = [((None, None), w) for w in d["text"].split()]
            notes = take_remarks(read, d["volume"])
            if notes:
                d["text"] = " ".join(w for _, w in read)
                d["footnotes"] = f"{d['footnotes']} {' '.join(w for _, w in notes)}".strip()


def table(name):
    path = ROOT / "data" / "manual" / name
    if not path.exists():       # an empty list instead would drop the corrections without a word
        raise SystemExit(f"missing: {path}")
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


MONTHS = "januara|februara|marta|aprila|maja|juna|jula|augusta|septembra|oktobra|novembra|decembra|" \
         "siječnja|veljače|ožujka|travnja|svibnja|lipnja|srpnja|kolovoza|rujna|listopada|studenoga?|prosinca"


def issue_place(date_text):
    """The place after the date, allowing for brackets, a misread "U", a gloss in brackets and stray marks."""
    date_text = re.sub(r"[\s;/\-.*»¹²³⁴]+$", "", date_text)
    # from Vol. XIII the Latin form follows in brackets: "U Zadru. (Jadre)", "U Križevcima (In Crisio)", "U Senju.¹ (Segnie),"
    glossed = re.sub(r"(?<=[a-zčćžšđ])[.,]?[¹²³⁴]?\s*\((?!U\s)(?:In\s+)?[A-Z][^()?]*\)[\s,.]*$", "", date_text)
    glossed = re.sub(r"[\s;/\-.*»¹²³⁴]+$", "", glossed)
    if not re.search(r"(?:%s)$" % MONTHS, glossed):     # "(Zadar)" right after the date is the place itself
        date_text = glossed
    found = re.search(r"(?:[.,»*\-¹²³⁴]\)?|(?<=[a-z]{3}))\s*\(?\s*(?:U|Ü|ü|II|TJ|tt)\s+\(?((?:(?:Sv|Stol)\.\s*)?[^.()]+?(?:\s*\([^.()]+\))?)\)?\s*[.)]*\s*$", date_text)
    if found:
        return f"U {found.group(1).strip(' ;,/*')}"
    # Vol. XIII: "Na Visu", or a foreign or editor's place in the nominative: "Avignon", "Bologna", "(Zadar)"
    found = re.search(r"(?:%s)\.?[¹²³⁴]?\s+\(?((?:Na\s+)?[A-ZČŠŽĆĐ][\wčćžšđü]+)\)?$" % MONTHS, date_text)
    return found.group(1) if found else None


def correct(text, changes):
    """Replace words by position, keeping the spacing. Stops if the raw word moved."""
    parts = re.split(r"(\s+)", text.strip())
    for position, (old, new) in changes.items():
        if position * 2 >= len(parts) or parts[position * 2] != old:
            raise SystemExit(f"correction no longer fits: {old!r} -> {new!r}; rerun ocr_correct.py")
        parts[position * 2] = new
    return re.sub(r"  +", " ", "".join(parts)).strip()      # a word joined to its neighbour leaves a gap


def main():
    DB.unlink(missing_ok=True)
    con = sqlite3.connect(DB)
    con.executescript((ROOT / "db" / "schema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO volume VALUES (?,?,?,?,?,?,?,?)",
                    [(key, *value) for key, value in VOLUMES.items()])

    place_of = {}
    with (ROOT / "data" / "manual" / "issue_places.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            con.execute("INSERT INTO place VALUES (?,?,?,?,'unreviewed','entered by assistant','point',?)",
                        (row["place_id"], row["name"], row["lat"], row["lon"], row["name_hr"]))
            for form in row["printed_forms"].split("|"):
                place_of[form] = row["place_id"]

    for r in table("places.csv"):
        con.execute("INSERT INTO place VALUES (?,?,?,?,'unreviewed',?,?,?)",
                    (r["place_id"], r["name"], r["lat"], r["lon"], r["coord_source"], r["precision"], r["name_hr"]))

    fixes, applied = corrections(), 0
    dates = {r["id"]: r for r in table("document_overrides.csv")}
    readings = {(r["id"], r["kind"]): r for r in table("classification_overrides.csv")}
    decided = decisions()
    moves, texts, where = {}, {}, {}
    written_at = {r["document_id"]: r for r in table("issue_place_ids.csv")}
    newer = {r["document_id"]: r for r in table("editions.csv")}
    for name, found in (("field_moves.csv", moves), ("field_text.csv", texts)):
        for r in table(name):
            found.setdefault(r["id"], []).append(r)
    for path in sorted((ROOT / "data" / "documents").glob("*.jsonl")):
        for line in path.open(encoding="utf-8"):
            d = json.loads(line)
            for (doc_id, field, position), r in decided.items():
                if doc_id == d["id"] and field != "document" and r["decision"] == "fixed":
                    raw = d[field].split()[int(position)]
                    fixes.setdefault((doc_id, field), {})[int(position)] = (raw, r["new"])
            for field in ("date_text", "regest_hr", "text", "source_note", "footnotes"):
                changes = fixes.get((d["id"], field))
                if changes:
                    d[field] = correct(d[field], changes)
                    applied += len(changes)
            rearrange(d, moves.get(d["id"], []), texts.get(d["id"], []), where)
            edition, cdc_text = newer.get(d["id"]), None
            if edition:                             # a newer edition replaces the text and its apparatus
                cdc_text, d["footnotes"] = d["text"], edition["notes"]
                path_of = ROOT / "data" / "manual" / "edition_texts" / f"{d['id']}.txt"
                d["text"] = path_of.read_text(encoding="utf-8").strip()
            checked = dates.get(d["id"])
            if checked:
                d["date_text"] = checked["date_text"]
                for part in ("year", "month", "day"):
                    d[part] = int(checked[part]) if checked[part] else None
            # only a single, plain "U <place>" is linked; lists and doubts stay unlinked
            d["place_as_printed"] = issue_place(d["date_text"]) or d["place_as_printed"]
            printed = (d["place_as_printed"] or "").strip(" ;,/")
            place_id = place_of.get(re.sub(r"^(?:U|Na) ", "", printed))
            by_hand = written_at.get(d["id"])           # places the printed form does not settle
            if by_hand:
                place_id = by_hand["place_id"]
            dl = DL_NUMBER.search(d["source_note"])
            con.execute(
                "INSERT INTO document VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (d["id"], f"cdc-{d['volume']:02d}", d["number"], d["printed_page"],
                 d["pdf_page"], d["date_text"], d["year"], d["month"], d["day"],
                 d["place_as_printed"], place_id,
                 dl.group(1).replace(".", "") if dl else None,
                 d["source_note"], d["footnotes"], " ".join(d["flags"])))
            for kind, value in classify(d["regest_hr"], d["source_note"]):
                # a reading replaces the rule; only a person's counts as confirmed
                reading = readings.get((d["id"], kind))
                method = (reading.get("method") or "human") if reading else "rule"
                con.execute("INSERT INTO classification VALUES (?,?,?,?,?)",
                            (d["id"], kind, reading["value"] if reading else value,
                             method, "confirmed" if method == "human" else "open"))
            for kind, key in (("original", "text"), ("regest_hr", "regest_hr")):
                if d[key]:
                    # the printed Croatian summary is the editor's, read by OCR
                    con.execute("INSERT INTO text VALUES (?,?,?,?,0)",
                                (d["id"], kind, d[key], "edition" if edition and kind == "original" else "ocr"))
            if cdc_text:
                con.execute("INSERT INTO text VALUES (?,'original_cdc',?,'ocr',0)", (d["id"], cdc_text))
    for r in written_at.values():
        if r["certainty"] == "doubtful":
            con.execute("INSERT INTO text_flag (document_id, field, reason, level, status, note) "
                        "VALUES (?,'document','place_doubtful','low','open',?)", (r["document_id"], r["note"]))
    for r in table("persons.csv"):
        con.execute("INSERT INTO person VALUES (?,?)", (r["person_id"], r["name"]))
    for r in table("person_mentions.csv"):
        con.execute("INSERT INTO person_mention VALUES (?,?,?,?,?,?,?)",
                    (r["document_id"], r["person_id"], r["quote"], r["role"], r["office"] or None,
                     r["kinship"] or None, r["certainty"]))
    for r in table("place_mentions.csv"):
        con.execute("INSERT INTO place_mention VALUES (?,?,?,?,?,?,?)",
                    (r["document_id"], r["as_printed"], r["role"], r["place_id"] or None,
                     r["certainty"], r["note"] or None, r.get("source") or "regest"))
    for r in table("charter_images.csv"):
        con.execute("INSERT INTO charter_image VALUES (?,?,?,?,?,?,?)",
                    (r["document_id"], r["dl_number"], r["url"], r["record_date"], r["form"] or None,
                     r["match"], r["note"] or None))
    for r in table("literature.csv"):
        con.execute("INSERT INTO literature VALUES (?,?,?)", (r["key"], r["citation"], r["url"] or None))
    for r in table("charter_literature.csv"):
        con.execute("INSERT INTO charter_literature VALUES (?,?,?,?,?)",
                    (r["document_id"], r["key"], r["pages"] or None, r["used_en"], r["used_hr"]))
    for r in table("charter_links.csv"):
        con.execute("INSERT INTO charter_link VALUES (?,?,?,?,?,?,?,?,?)",
                    (r["document_id"], r["kind"], r["target_id"] or None, r["cited"] or None, r["by_en"] or None,
                     r["by_hr"] or None, r["certainty"], r["note_en"] or None, r["note_hr"] or None))
    for r in table("prices.csv"):
        con.execute("INSERT INTO price VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (r["document_id"], r["kind"], r["object"], float(r["amount"]), r["unit"], r["gonjaj"] or None,
                     r["certainty"], r["quote"], r["note_en"] or None, r["note_hr"] or None))
    for r in table("walk_points.csv"):
        con.execute("INSERT INTO walk_point VALUES (?,?,?,?,?,?,?,?,?)",
                    (r["document_id"], r["steps"] or None, r["name_en"], r["name_hr"], float(r["lat"]),
                     float(r["lon"]), r["certainty"], r["note_en"], r["note_hr"]))
    for r in table("boundary_walks.csv"):
        con.execute("INSERT INTO boundary_step VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (r["document_id"], r["step"], r["latin"], r["landmark_latin"], r["landmark_en"],
                     r["heading"] or None, r["stated"] or None, r["length"] or None, r["note"] or None,
                     r["landmark_hr"], r["note_hr"] or None))
    for r in newer.values():
        con.execute("INSERT INTO edition_text VALUES (?,?,?,?)",
                    (r["document_id"], r["key"], r["where_en"], r["where_hr"]))
    checked_dates = set()
    for r in table("date_checks.csv"):
        con.execute("INSERT INTO date_check VALUES (?,?,?,?)",
                    (r["id"], r["status"], r["note_en"], r["note_hr"] or None))
        checked_dates.add(r["id"])
        if r["status"] == "doubtful":
            con.execute("INSERT INTO text_flag (document_id, field, reason, level, status, note) "
                        "VALUES (?,'document','date_doubtful','high','open',?)", (r["id"], r["note_en"]))
    # differences found by check_dates.py (on the previous build) that nobody has looked at yet
    for path in sorted((ROOT / "data" / "review").glob("dates_*.csv")):
        with path.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["verdict"] == "differs" and r["id"] not in checked_dates:
                    con.execute("INSERT INTO text_flag (document_id, field, reason, level, status, note) "
                                "VALUES (?,'document','date_differs_from_text','high','open',?)",
                                (r["id"], r["from_text"]))
    moved = {at: [(position, len(new.split()) - 1) for position, (_, new) in changes.items()]
             for at, changes in fixes.items()}
    matched, unmatched = load_flags(con, decided, moved, where, newer)
    for path in sorted((ROOT / "data" / "manual").glob("summaries_vol*.csv")):
        for r in table(path.name):
            method = "machine" if r["source"] == "charter" else "edition"
            for language in ("en", "hr"):
                con.execute("INSERT INTO text VALUES (?,?,?,?,0)",
                            (r["document_id"], f"summary_{language}", r[f"summary_{language}"], method))
                if r[f"doubt_{language}"]:
                    con.execute("INSERT INTO text_flag (document_id, field, reason, level, status, note) "
                                "VALUES (?,?,'summary_doubt','low','open',?)",
                                (r["document_id"], f"summary_{language}", r[f"doubt_{language}"]))
    print(f"review decisions: {matched} matched a flag, {unmatched} did not")
    con.execute("INSERT INTO text_search SELECT document_id, kind, body FROM text WHERE kind <> 'original_cdc'")
    loaded = engel.load(con)
    con.commit()
    if loaded:
        print(f"Engel: {loaded[0]} Slavonian settlements, {loaded[1]} with coordinates")
    print("OCR corrections applied:", applied)
    for label, sql in (
            ("documents", "SELECT count(*) FROM document"),
            ("texts", "SELECT count(*) FROM text"),
            ("with linked place of issue", "SELECT count(issue_place_id) FROM document"),
            ("with printed place of issue", "SELECT count(issue_place_printed) FROM document"),
            ("place mentions", "SELECT count(*) FROM place_mention"),
            ("place mentions located", "SELECT count(place_id) FROM place_mention"),
            ("with DL number", "SELECT count(dl_number) FROM document"),
            ("open flags, high", "SELECT count(*) FROM text_flag WHERE status='open' AND level='high'"),
            ("open flags, low", "SELECT count(*) FROM text_flag WHERE status='open' AND level='low'"),
            ("documents with no open flag",
             "SELECT count(*) FROM v_document_quality WHERE open_high=0 AND open_low=0")):
        print(f"{label}: {con.execute(sql).fetchone()[0]}")
    print("foreign key errors:", len(con.execute("PRAGMA foreign_key_check").fetchall()))
    con.close()


if __name__ == "__main__":
    main()
