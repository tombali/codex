"""Look at a word on the scan, and record what the page says.

    python pipeline/page.py show 09-449 Folensem [--zoom]       cut the line out as a PNG
    python pipeline/page.py fix 09-449 Folensem Polensem        record a reading made on the page
                                      [--field text] [--pos N]

`fix` writes data/manual/ocr_corrections_volNN.csv (rule checked_on_scan), rebuilds the database and keeps
the summary tied to the new text. For whole batches of doubtful words use scan_check.py.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf

from manual import Table, charter_id
import summaries

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ("date_text", "regest_hr", "text", "source_note", "footnotes")


def document(key):
    path = ROOT / "data" / "documents" / f"cdc_vol{key[4:6]}.jsonl"
    return next(d for d in map(json.loads, path.open(encoding="utf-8")) if d["id"] == key)


def show(key, word, zoom):
    d = document(key)
    pdf = pymupdf.open(next((ROOT / "sources" / "primary").glob(f"cdc_vol{key[4:6]}_*.pdf")))
    for number in (d["pdf_page"], *range(d["pdf_page"] + 1, d["pdf_page"] + 12), d["pdf_page"] - 1):
        if not 0 < number <= pdf.page_count:
            continue
        page = pdf[number - 1]
        hits = page.search_for(word)
        if not hits:
            continue
        box = hits[0]
        clip = (pymupdf.Rect(box.x0 - 6, box.y0 - 4, box.x1 + 6, box.y1 + 4) if zoom
                else pymupdf.Rect(0, box.y0 - 16, page.rect.width, box.y1 + 16))
        out = Path(tempfile.gettempdir()) / f"{key}_{number}{'_zoom' if zoom else ''}.png"
        page.get_pixmap(dpi=700 if zoom else 200, clip=clip).save(out)
        print(f"{out}  (PDF page {number}, {len(hits)} on the page)")
        return
    print(f"{word!r} not found by the PDF's text layer near page {d['pdf_page']}")


def fix(key, word, new, field=None, position=None):
    d = document(key)
    table = Table(f"ocr_corrections_vol{key[4:6]}")
    done = {(r["field"], int(r["position"])): r for r in map(table.row, table.records) if r and r["id"] == key}
    hits = []
    for name in [field] if field else FIELDS:
        for i, raw in enumerate((d.get(name) or "").split()):
            r = done.get((name, i))
            now = r["new"] if r and r["accept"] == "1" else raw
            if word in now and (position is None or i == position):
                hits.append((name, i, raw, now))
    if len(hits) != 1:
        words = {name: (d.get(name) or "").split() for name in FIELDS}
        for name, i, _, _ in hits:
            print(f"  --field {name} --pos {i}: {' '.join(words[name][max(0, i - 4):i + 5])}")
        raise SystemExit(f"{len(hits)} places read {word!r}; choose one" if hits else f"{word!r} not found")
    name, i, raw, now = hits[0]
    made = summaries.rows().get(key)
    con = summaries.database()
    current = made and made["text_sha"] == summaries.sha(summaries.texts(con)[key])
    con.close()
    table.upsert({"id": key, "field": name, "position": str(i), "old": raw, "new": now.replace(word, new),
                  "rule": "checked_on_scan", "accept": "1"}, ["id", "field", "position"])
    table.save()
    subprocess.run([sys.executable, str(ROOT / "pipeline" / "02_build_db.py")], cwd=ROOT, check=True,
                   capture_output=True)
    print(f"recorded {key} {name} {i}: {raw!r} -> {now.replace(word, new)!r}; database rebuilt")
    if current:
        con = summaries.database()
        sha = summaries.sha(summaries.texts(con)[key])
        con.close()
        if sha != made["text_sha"]:
            rows = Table(f"summaries_vol{key[4:6]}")
            rows.upsert({"document_id": key, "text_sha": sha}, ["document_id"])
            rows.save()
            print("summary kept (check that the corrected word does not change it)")
    print("run pipeline/build.py when the corrections are done: quotations may need updating")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    options = {}
    for name in ("--field", "--pos"):
        if name in a:
            i = a.index(name)
            options[name] = a[i + 1]
            del a[i:i + 2]
    zoom = "--zoom" in a
    a = [x for x in a if x != "--zoom"]
    if len(a) == 3 and a[0] == "show":
        show(charter_id(a[1]), a[2], zoom)
    elif len(a) == 4 and a[0] == "fix":
        fix(charter_id(a[1]), a[2], a[3], options.get("--field"),
            int(options["--pos"]) if "--pos" in options else None)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
