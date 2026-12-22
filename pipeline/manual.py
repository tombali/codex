"""Read and change rows of the hand-made tables in data/manual/ without disturbing the rest.

    python pipeline/manual.py get TABLE col=value ...
    python pipeline/manual.py set TABLE --key col[,col] col=value ...   add the row, or fill empty fields of the matching one
    python pipeline/manual.py set TABLE --key ... --replace col=value   also overwrite fields that already have a value
    python pipeline/manual.py rm TABLE col=value ...
    python pipeline/manual.py override 08-0073 action "Sale or purchase"     (issuer, action, form, ...)

TABLE is a file name with or without .csv. Only the touched record is rewritten; line endings are kept.
`set` never overwrites a filled field silently: without --replace it shows the old and new values and stops
(a matching row may already hold an earlier reading, e.g. a citation from another session); with --replace it
prints what it changed.
"""
import csv
import io
import re
import sys
from pathlib import Path

MANUAL = Path(__file__).resolve().parent.parent / "data" / "manual"


def charter_id(text):
    """'08-73', 'cdc-08-0073' -> 'cdc-08-0073'."""
    m = re.fullmatch(r"(?:cdc-)?(\d{1,2})[-/](\d{1,4})", text.strip())
    if not m:
        raise SystemExit(f"not a charter id: {text}")
    return f"cdc-{int(m.group(1)):02d}-{int(m.group(2)):04d}"


class Table:
    def __init__(self, name):
        self.path = MANUAL / (name if name.endswith(".csv") else name + ".csv")
        raw = self.path.read_bytes().decode("utf-8")
        self.bom = raw.startswith("﻿")
        raw = raw.lstrip("﻿")
        self.newline = "\r\n" if "\r\n" in raw else "\n"
        records, pending = [], ""
        for line in raw.splitlines(keepends=True):
            pending += line
            if pending.count('"') % 2 == 0:             # a quoted field may run over several lines
                records.append(pending.rstrip("\r\n"))
                pending = ""
        self.header = next(csv.reader([records[0]]))
        self.records = records[1:]

    def row(self, record):
        values = next(csv.reader(io.StringIO(record, newline="")), [])
        return dict(zip(self.header, values + [""] * (len(self.header) - len(values))))

    def line(self, row):
        out = io.StringIO()
        csv.writer(out, lineterminator="").writerow([row.get(c, "") for c in self.header])
        return out.getvalue()

    def find(self, wanted):
        unknown = set(wanted) - set(self.header)
        if unknown:
            raise SystemExit(f"{self.path.name} has no column {sorted(unknown)}; columns: {self.header}")
        return [i for i, record in enumerate(self.records)
                if record and all(self.row(record)[k] == v for k, v in wanted.items())]

    def upsert(self, values, keys):
        """Change the one row matching `keys`, or append. Returns 'changed' or 'added'."""
        hits = self.find({k: values[k] for k in keys})
        if len(hits) > 1:
            raise SystemExit(f"{len(hits)} rows match {keys}; give a narrower --key")
        if hits:
            self.records[hits[0]] = self.line({**self.row(self.records[hits[0]]), **values})
            return "changed"
        self.find(values)                                # checks the column names
        self.records.append(self.line(values))
        return "added"

    def differences(self, values, keys):
        """Fields of the row matching `keys` that already hold a different, non-empty value: {col: (old, new)}."""
        hits = self.find({k: values[k] for k in keys})
        if len(hits) != 1:
            return {}
        old = self.row(self.records[hits[0]])
        return {c: (old[c], v) for c, v in values.items() if old.get(c) and old[c] != v}

    def remove(self, wanted):
        hits = set(self.find(wanted))
        self.records = [r for i, r in enumerate(self.records) if i not in hits]
        return len(hits)

    def save(self):
        body = self.newline.join([self.line(dict(zip(self.header, self.header))), *self.records]) + self.newline
        self.path.write_bytes((("﻿" if self.bom else "") + body).encode("utf-8"))


def pairs(args):
    found = dict(a.split("=", 1) for a in args)
    for key in ("document_id", "id"):
        if key in found:
            found[key] = charter_id(found[key])
    return found


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if not args:
        raise SystemExit(__doc__)
    command = args.pop(0)
    if command == "override":
        table = Table("classification_overrides")
        key, kind, value = charter_id(args[0]), args[1], args[2]
        print(table.upsert({"id": key, "kind": kind, "value": value, "method": "machine"},
                           ["id", "kind"]), key, kind, value)
        table.save()
        return
    table = Table(args.pop(0))
    if command == "set":
        keys = args[args.index("--key") + 1].split(",")
        del args[args.index("--key"):args.index("--key") + 2]
        replace = "--replace" in args
        args = [a for a in args if a != "--replace"]
        values = pairs(args)
        diff = table.differences(values, keys)
        for col, (old, new) in diff.items():
            print(f"  {col}:\n    old: {old}\n    new: {new}")
        if diff and not replace:
            raise SystemExit(f"not changed: the row {', '.join(values[k] for k in keys)} already has other values "
                             f"(above). Merge them into the new text, or repeat with --replace.")
        print(table.upsert(values, keys) + (" (replaced the old values above)" if diff else ""))
        table.save()
    elif command == "get":
        hits = table.find(pairs(args))
        for i in hits[:40]:
            print(table.records[i])
        print(f"{len(hits)} rows; columns: {','.join(table.header)}")
    elif command == "rm":
        print(table.remove(pairs(args)), "removed")
        table.save()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
