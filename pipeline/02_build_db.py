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
VOLUMES = {
    "cdc-08": ("Codex diplomaticus regni Croatiae, Dalmatiae et Slavoniae, vol. VIII (1910)",
               1301, 1320, "Public Domain Mark (HAZU DiZbi)",
               "https://dizbi.hazu.hr/?pr=i&id=197004"),
}
# "M. O. D. L. no. 1971" = Hungarian National Archives, Diplomatic Archive (DL)
DL_NUMBER = re.compile(r"D\.?\s?[LI]\.?,?\s*(?:no|br)?\.?\s*(\d{1,3}\.\d{3}|\d{3,6})")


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


def load_flags(con, decided):
    used = set()
    for path in sorted((ROOT / "data" / "review").glob("uncertain_*.csv")):
        with path.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                key = (r["id"], r["field"], r["position"] or r["reason"])
                d = decided.get(key)
                if d:
                    used.add(key)
                con.execute("INSERT INTO text_flag VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                            (r["id"], r["field"], r["position"] or None, r["pdf_page"] or None,
                             r["word"], r["raw_word"], r["reading_general"], r["reading_latin"],
                             r["reason"], r["level"], d["decision"] if d else "open",
                             d["note"] if d else None))
    # decisions about words that were never flagged are applied, but worth knowing
    return len(used), len(decided) - len(used)


def table(name):
    path = ROOT / "data" / "manual" / name
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def issue_place(date_text):
    """The place after the date, allowing for brackets and a misread "U"."""
    found = re.search(r"[.,]\s*\(?\s*(?:U|Ü|ü|II|TJ|tt)\s+\(?([^.()]+?)\)?\s*[.)]*\s*$", date_text)
    return f"U {found.group(1).strip(' ;,/*')}" if found else None


def correct(text, changes):
    """Replace words by position, keeping the spacing. Stops if the raw word moved."""
    parts = re.split(r"(\s+)", text.strip())
    for position, (old, new) in changes.items():
        if position * 2 >= len(parts) or parts[position * 2] != old:
            raise SystemExit(f"correction no longer fits: {old!r} -> {new!r}; rerun ocr_correct.py")
        parts[position * 2] = new
    return "".join(parts)


def main():
    DB.unlink(missing_ok=True)
    con = sqlite3.connect(DB)
    con.executescript((ROOT / "db" / "schema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO volume VALUES (?,?,?,?,?,?)",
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
    human = {(r["id"], r["kind"]): r["value"] for r in table("classification_overrides.csv")}
    decided = decisions()
    for path in sorted((ROOT / "data" / "documents").glob("*.jsonl")):
        for line in path.open(encoding="utf-8"):
            d = json.loads(line)
            for (doc_id, field, position), r in decided.items():
                if doc_id == d["id"] and field != "document" and r["decision"] == "fixed":
                    raw = d[field].split()[int(position)]
                    fixes.setdefault((doc_id, field), {})[int(position)] = (raw, r["new"])
            for field in ("date_text", "regest_hr", "text", "source_note"):
                changes = fixes.get((d["id"], field))
                if changes:
                    d[field] = correct(d[field], changes)
                    applied += len(changes)
            checked = dates.get(d["id"])
            if checked:
                d["date_text"] = checked["date_text"]
                for part in ("year", "month", "day"):
                    d[part] = int(checked[part]) if checked[part] else None
            # only a single, plain "U <place>" is linked; lists and doubts stay unlinked
            d["place_as_printed"] = issue_place(d["date_text"]) or d["place_as_printed"]
            printed = (d["place_as_printed"] or "").strip(" ;,/")
            place_id = place_of.get(printed[2:]) if printed.startswith("U ") else None
            dl = DL_NUMBER.search(d["source_note"])
            con.execute(
                "INSERT INTO document VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (d["id"], f"cdc-{d['volume']:02d}", d["number"], d["printed_page"],
                 d["pdf_page"], d["date_text"], d["year"], d["month"], d["day"],
                 d["place_as_printed"], place_id,
                 dl.group(1).replace(".", "") if dl else None,
                 d["source_note"], d["footnotes"], " ".join(d["flags"])))
            for kind, value in classify(d["regest_hr"], d["source_note"]):
                chosen = human.get((d["id"], kind))
                con.execute("INSERT INTO classification VALUES (?,?,?,?,?)",
                            (d["id"], kind, chosen or value,
                             "human" if chosen else "rule", "confirmed" if chosen else "open"))
            for kind, key in (("original", "text"), ("regest_hr", "regest_hr")):
                if d[key]:
                    # the printed Croatian summary is the editor's, read by OCR
                    con.execute("INSERT INTO text VALUES (?,?,?,'ocr',0)", (d["id"], kind, d[key]))
    for r in table("place_mentions.csv"):
        con.execute("INSERT INTO place_mention VALUES (?,?,?,?,?,?)",
                    (r["document_id"], r["as_printed"], r["role"], r["place_id"] or None,
                     r["certainty"], r["note"] or None))
    for r in table("boundary_walks.csv"):
        con.execute("INSERT INTO boundary_step VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (r["document_id"], r["step"], r["latin"], r["landmark_latin"], r["landmark_en"],
                     r["heading"] or None, r["stated"] or None, r["length"] or None, r["note"] or None,
                     r["landmark_hr"], r["note_hr"] or None))
    matched, unmatched = load_flags(con, decided)
    for path in sorted((ROOT / "data" / "manual").glob("summaries_en_*.csv")):
        for r in table(path.name):
            con.execute("INSERT INTO text VALUES (?,'translation_en',?,'machine',0)",
                        (r["document_id"], r["translation_en"]))
            if r["doubt"]:
                con.execute("INSERT INTO text_flag (document_id, field, reason, level, status, note) "
                            "VALUES (?,'translation_en','translation_doubt','low','open',?)",
                            (r["document_id"], r["doubt"]))
    print(f"review decisions: {matched} matched a flag, {unmatched} did not")
    con.execute("INSERT INTO text_search SELECT document_id, kind, body FROM text")
    loaded = engel.load(con)
    con.commit()
    if loaded:
        print(f"Engel (local only): {loaded[0]} Slavonian settlements, {loaded[1]} with coordinates")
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
