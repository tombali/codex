"""Blind second reading: a fresh agent reads the charters without seeing the database.

    python pipeline/second_reading.py prepare DIR [--volume 10 [--also 196,232]]   writes DIR/charters.txt
    (an agent follows docs/second_reading.md and writes DIR/reading.json)
    python pipeline/second_reading.py prepare DIR --volume 16 17 --risky [--parts 6]   DIR/1 to DIR/6, one agent each
    python pipeline/second_reading.py compare DIR                 lists where the two readings differ

DIR is a temporary folder outside the repository. Without --volume the charters are those of the
accuracy sample. --also adds charters of the volume that an earlier stage left to be checked; charters
printed without their text are never drawn. --risky takes instead every charter with a doubt in its summary,
every dispute and the longest tenth of each volume, but not those in data/manual/second_readings.csv, which lists
what was read twice: `compare` adds to it. The result is agreement between two machine readings, not measured accuracy.
"""
import collections
import datetime
import json
import random
import sqlite3
import sys
from pathlib import Path

import sample
from manual import Table

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ("issuer", "action", "form", "tradition", "archive")


def database():
    return sqlite3.connect(f"file:{(ROOT / 'db' / 'codex.sqlite').as_posix()}?mode=ro", uri=True)


def risky(con, volumes):
    """The charters most likely to be wrong that had one reading only."""
    table = Table("second_readings")
    done = {table.row(r)["document_id"] for r in table.records if r}
    doubted = {r[0] for r in con.execute("SELECT document_id FROM text_flag WHERE reason='summary_doubt'")}
    disputes = {r[0] for r in con.execute(
        "SELECT document_id FROM classification WHERE kind='action' AND value='Dispute or settlement'")}
    chosen = {}
    for volume in volumes:
        lengths = dict(con.execute(
            "SELECT document_id, length(body) FROM document JOIN text USING (document_id) WHERE volume_id=? "
            "AND kind='original' AND trim(body)<>''", (f"cdc-{volume:02d}",)))
        longest = set(sorted(lengths, key=lengths.get)[-(len(lengths) // 10):])
        chosen.update({k: n for k, n in lengths.items() if k not in done and k in doubted | disputes | longest})
    return chosen


def prepare_risky(folder, volumes, parts):
    con = database()
    chosen = risky(con, volumes)
    shares = [[0, []] for _ in range(parts)]
    for key in sorted(chosen, key=chosen.get, reverse=True):      # each agent gets about the same amount of text
        share = min(shares, key=lambda s: s[0])
        share[0] += chosen[key]
        share[1].append(key)
    for number, (_, keys) in enumerate(shares, 1):
        write(con, folder / str(number), sorted(keys))


def prepare(folder, volume, also=()):
    con = database()
    if volume:
        every = [r[0] for r in con.execute(
            "SELECT document_id FROM document JOIN text USING (document_id) WHERE volume_id=? AND kind='original' "
            "AND trim(body)<>'' ORDER BY document_id", (f"cdc-{volume:02d}",))]
        keys = sorted(random.Random(sample.SEED).sample(every, min(sample.SIZE, len(every))))
        added = [f"cdc-{volume:02d}-{int(n):04d}" for n in also]
        if missing := set(added) - set(every):
            sys.exit(f"no text for {sorted(missing)}")
        keys = sorted(set(keys) | set(added))
    else:
        keys = sample.ids(con)
    write(con, folder, keys)


def write(con, folder, keys):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "charters.txt").open("w", encoding="utf-8") as out:
        for key in keys:                      # only the text and the source note: none of our readings
            text = con.execute("SELECT body FROM text WHERE document_id=? AND kind='original'", (key,)).fetchone()
            note = con.execute("SELECT source_note FROM document WHERE document_id=?", (key,)).fetchone()[0]
            out.write(f"\n=== {key}\nSOURCE NOTE: {' '.join(note.split())}\n"
                      f"TEXT: {' '.join((text or [''])[0].split())}\n")
    print(f"{folder / 'charters.txt'}: {len(keys)} charters")
    for kind in FIELDS:
        print(kind, [r[0] for r in con.execute(
            "SELECT DISTINCT value FROM classification WHERE kind=? ORDER BY 1", (kind,))])


def compare(folder):
    readings = json.loads((folder / "reading.json").read_text(encoding="utf-8"))
    con = database()
    tally = collections.defaultdict(lambda: [0, 0, 0])      # same, different, second reader had none
    lines = collections.defaultdict(list)

    def put(field, key, ours, theirs, silent=False):
        i = 2 if silent else 0 if ours == theirs else 1
        tally[field][i] += 1
        if i:
            lines[field].append(f"{key}  ours={ours} | other={theirs}")

    beside = []
    for key, other in sorted(readings.items()):
        year, month, day, place, printed, date_text = con.execute(
            """SELECT year, month, day, p.name, issue_place_printed, date_text FROM document
               LEFT JOIN place p ON p.place_id = issue_place_id WHERE document_id=?""", (key,)).fetchone()
        ours = "-".join([str(year)] + [f"{v:02d}" for v in (month, day) if v]) if year else None
        put("date", key, ours, other["date"], other["date"] is None and ours is not None)
        classes = dict(con.execute("SELECT kind, value FROM classification WHERE document_id=?", (key,)))
        for field in FIELDS:
            put(field, key, classes.get(field), other[field],
                other[field] in (None, "unknown") and classes.get(field) != other[field])
        amounts = sorted(r[0] for r in con.execute("SELECT amount FROM price WHERE document_id=?", (key,)))
        theirs = sorted(float(p["amount"]) for p in other.get("prices", []) if p.get("amount") is not None)
        if amounts or theirs:
            put("prices", key, amounts, theirs)
        # free text: no program can judge it, so both are printed to be read side by side
        english = con.execute("SELECT body FROM text WHERE document_id=? AND kind='summary_en'", (key,)).fetchone()
        mentions = [r[0] for r in con.execute("SELECT as_printed FROM place_mention WHERE document_id=?", (key,))]
        beside.append(f"\n{key}   date line: {date_text}\n  place of writing: {place or printed} | {other.get('place')}"
                      f"\n  A: {english[0] if english else ''}\n  B: {other.get('summary')}"
                      f"\n  places A: {mentions}\n  places B: {other.get('places')}"
                      f"\n  refers to: {other.get('refers_to')}\n  unsure: {other.get('unsure')}")
    for field, (same, differ, none) in tally.items():
        print(f"{field:10} same {same:3}  differ {differ:3}  second reader had none {none:3}")
    for field, found in lines.items():
        print(f"\n## {field}", *found, sep="\n  ")
    table = Table("second_readings")
    for key in sorted(readings):
        if not table.find({"document_id": key}):
            table.upsert({"document_id": key, "read_on": datetime.date.today().isoformat()}, ["document_id"])
    table.save()
    (folder / "side_by_side.txt").write_text("\n".join(beside), encoding="utf-8")
    print(f"\nRead {folder / 'side_by_side.txt'}: summaries, places of writing, places named, links.")


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("prepare", "compare"):
        sys.exit(__doc__)
    folder = Path(sys.argv[2])
    if sys.argv[1] == "compare":
        compare(folder)
    elif "--risky" in sys.argv:
        at = sys.argv.index("--volume") + 1
        volumes = []
        while at < len(sys.argv) and sys.argv[at].isdigit():
            volumes.append(int(sys.argv[at]))
            at += 1
        parts = int(sys.argv[sys.argv.index("--parts") + 1]) if "--parts" in sys.argv else 1
        prepare_risky(folder, volumes, parts)
    else:
        volume = int(sys.argv[sys.argv.index("--volume") + 1]) if "--volume" in sys.argv else None
        also = sys.argv[sys.argv.index("--also") + 1].split(",") if "--also" in sys.argv else ()
        if also and not volume:
            sys.exit("--also needs --volume")
        prepare(folder, volume, also)


if __name__ == "__main__":
    main()
