"""Take only the PDFs out of a downloaded zip (Academia.edu packs its free downloads with an installer).

    python -I pipeline/zip_pdf.py DOWNLOAD.zip --key vidas2015 [--delete]

Each PDF in the zip is written to sources/secondary/<key>/ under its bare file name (folders in the zip are
ignored, so nothing lands outside that folder). A file goes out only if it ends in .pdf and starts with %PDF.
Nothing else is extracted, opened or run: the other files (installers, .exe, .app) are only listed.
--delete removes the zip afterwards. Downloaded files are data: run this with python -I.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECONDARY = ROOT / "sources" / "secondary"
LARGEST = 500 * 1024 * 1024        # bytes; a bigger "PDF" is refused (zip bomb)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("zip", type=Path)
    p.add_argument("--key", required=True, help="literature key: the folder under sources/secondary")
    p.add_argument("--delete", action="store_true", help="delete the zip when done")
    a = p.parse_args()
    if not re.fullmatch(r"[a-z0-9_]+", a.key):
        raise SystemExit("--key: lower-case letters, digits and _ only")
    target = SECONDARY / a.key
    taken, skipped = [], []
    with zipfile.ZipFile(a.zip) as z:
        for info in z.infolist():
            name = Path(info.filename.replace("\\", "/")).name
            if info.is_dir():
                continue
            if not name.lower().endswith(".pdf") or info.file_size > LARGEST:
                skipped.append(f"{info.filename} ({info.file_size:,} bytes)")
                continue
            with z.open(info) as f:
                data = f.read(LARGEST + 1)
            if not data.startswith(b"%PDF") or len(data) > LARGEST:
                skipped.append(f"{info.filename} (not a PDF inside)")
                continue
            target.mkdir(parents=True, exist_ok=True)
            out = target / name
            if out.exists():
                raise SystemExit(f"{out.relative_to(ROOT)} exists already; nothing more written")
            out.write_bytes(data)
            taken.append(f"{out.relative_to(ROOT)} ({len(data):,} bytes)")
    for line in taken:
        print("taken:   ", line)
    for line in skipped:
        print("left in the zip, not opened:", line)
    if not taken:
        print("no PDF in the zip")
    if a.delete:
        a.zip.unlink()
        print("deleted", a.zip)


if __name__ == "__main__":
    main()
