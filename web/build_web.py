"""Build the static site into web/site/ from db/codex.sqlite. Stdlib only.

Usage: python web/build_web.py

Data are plain <script> files, so the pages also work opened from disk.
"""
import hashlib
import json
import re
import shutil
import sqlite3
from pathlib import Path

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
SITE = WEB / "site"
PAGES = ["map", "compare", "charts", "explorer"]
# theme and language are set before the page is drawn, so it does not flash
HEAD_SCRIPT = ("<script>(function(){var d=document.documentElement,s={};try{s=localStorage}catch(e){}"
               "var q=new URLSearchParams(location.search).get('lang'),"
               "l=q||s.lang||(/^hr/i.test(navigator.language)?'hr':'en');d.lang=l==='hr'?'hr':'en';"
               "if(q&&s.setItem)s.setItem('lang',d.lang);"
               "if(s.theme==='light'||s.theme==='dark')d.dataset.theme=s.theme})()</script>")


def check_strings():
    """Every interface string needs both languages."""
    source = (WEB / "js" / "i18n.js").read_text(encoding="utf-8")
    table = source[source.index("const STR = {"):source.index("\n};")]
    names = re.findall(r"^\s+(\w+): \[", table, re.M)
    keys = set(names)
    if len(names) > len(keys):      # the later of two equal keys silently wins
        raise SystemExit(f"interface text given twice: {sorted(k for k in keys if names.count(k) > 1)}")
    used = set()
    for path in [*WEB.glob("js/*.js"), *WEB.glob("pages/*.html")]:
        text = path.read_text(encoding="utf-8")
        used |= set(re.findall(r"\bt\(\"(\w+)\"\s*[),]", text))      # skips built keys like "f_" + kind
        used |= set(re.findall(r'data-i18n(?:-aria|-ph)?="(\w+)"', text))
    # "machine" has no Croatian form: the note is only shown with the English translation
    empty = [k for k in re.findall(r'^\s+(\w+): \[[^\]]*""', table, re.M) if k != "machine"]
    if used - keys or empty:
        raise SystemExit(f"interface text missing: {sorted(used - keys)} empty: {empty}")


def write(name, variable, value):
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    path = SITE / "data" / name
    path.write_text(f"window.{variable}={text};\n", encoding="utf-8")


def main():
    check_strings()
    con = sqlite3.connect(f"file:{(ROOT / 'db' / 'codex.sqlite').as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "data").mkdir(parents=True)
    for folder in ("css", "js", "img"):
        shutil.copytree(WEB / folder, SITE / folder)

    classes = {}
    read_by = {(r[0], r[1]): r[2] for r in con.execute("SELECT document_id, kind, method FROM classification")}
    for r in con.execute("SELECT * FROM classification"):
        entry = classes.setdefault(r["document_id"], {"edition": []})
        if r["kind"] == "edition":
            entry["edition"].append(r["value"])
        else:
            entry[r["kind"]] = r["value"]
    texts = {}
    for r in con.execute("SELECT * FROM text"):
        texts.setdefault(r["document_id"], {})[r["kind"]] = r["body"]
    summary_doubts = {(r["document_id"], r["field"]): r["note"] for r in con.execute(
        "SELECT document_id, field, note FROM text_flag WHERE reason='summary_doubt' AND status='open'")}
    from_edition = {r[0] for r in con.execute("SELECT document_id FROM text WHERE kind='summary_en' AND method='edition'")}
    flags, doubts = {}, {}
    for r in con.execute("SELECT * FROM text_flag WHERE status='open'"):
        if r["field"] == "document":
            doubts.setdefault(r["document_id"], []).append(r["reason"])
        elif r["field"] in ("text", "regest_hr", "source_note"):
            flags.setdefault(r["document_id"], {}).setdefault(r["field"], {})[r["position"]] = [
                r["level"][0], r["raw_word"], r["reading_general"], r["reading_latin"], r["reason"]]

    mentions = {}
    for r in con.execute("SELECT * FROM place_mention"):
        mentions.setdefault(r["document_id"], []).append(
            [r["as_printed"], r["role"], r["place_id"], r["certainty"], r["note"]])
    links, prices = {}, {}
    for r in con.execute("SELECT * FROM charter_link"):
        extra = [r["cited"], r["by_en"], r["by_hr"], r["certainty"], r["note_en"], r["note_hr"]]
        links.setdefault(r["document_id"], []).append([r["kind"], "out", r["target_id"], *extra])
        if r["target_id"]:
            links.setdefault(r["target_id"], []).append([r["kind"], "in", r["document_id"], *extra])
    for r in con.execute("SELECT * FROM price"):
        prices.setdefault(r["document_id"], []).append(
            [r["kind"], r["object"], r["amount"], r["unit"], r["gonjaj"], r["certainty"], r["note_en"], r["note_hr"]])
    walks = {}
    for r in con.execute("SELECT * FROM boundary_step ORDER BY document_id, step"):
        words = texts[r["document_id"]]["original"].split()
        joined, quote = " ".join(words), r["latin"]
        start = joined[:joined.index(quote)].count(" ")        # word numbers of the quotation
        walks.setdefault(r["document_id"], []).append({
            "from": start, "to": start + quote.count(" "), "latin": r["landmark_latin"],
            "en": r["landmark_en"], "hr": r["landmark_hr"], "note_hr": r["note_hr"], "heading": r["heading"], "stated": r["stated"] == "yes",
            "length": r["length"] or 0, "note": r["note"]})

    literature = {}
    for r in con.execute("SELECT * FROM charter_literature JOIN literature USING (key)"):
        literature.setdefault(r["document_id"], []).append(
            [r["citation"], r["url"], r["pages"], r["used_en"], r["used_hr"]])
    dated = {r["document_id"]: [r["status"], r["note_en"], r["note_hr"]]
             for r in con.execute("SELECT * FROM date_check WHERE status<>'confirmed'")}
    images = {}
    for r in con.execute("SELECT * FROM charter_image ORDER BY record_date"):
        images.setdefault(r["document_id"], []).append(
            [r["url"], r["dl_number"], r["record_date"], r["form"], r["match"]])
    # a document printed twice is counted once: the printing whose date had to be corrected is left out
    twice = {r[0] for r in con.execute("""SELECT d.document_id FROM date_check d JOIN charter_link l
        ON l.kind='same' AND d.document_id IN (l.document_id, l.target_id) WHERE d.status='corrected'""")}
    newer = {r["document_id"]: [r["citation"], r["url"], r["where_en"], r["where_hr"]] for r in con.execute(
        "SELECT * FROM edition_text JOIN literature USING (key)")}
    editions_used = [[r["title"], r["documents"]] for r in con.execute("""SELECT v.title, count(*) documents
        FROM volume v JOIN document d USING (volume_id) GROUP BY v.volume_id ORDER BY v.volume_id""")]
    editions_used += [[r[0], r[1]] for r in con.execute("""SELECT l.citation, count(*) FROM edition_text e
        JOIN literature l USING (key) GROUP BY e.key ORDER BY l.citation""")]
    documents, volumes = [], {}
    for r in con.execute("SELECT * FROM document ORDER BY volume_id, number"):
        key = r["document_id"]
        c = classes[key]
        documents.append({
            "id": key, "vol": r["volume_id"], "n": r["number"], "y": r["year"], "m": r["month"],
            "d": r["day"], "date": r["date_text"], "page": r["printed_page"], "pdf": r["pdf_page"],
            "place": r["issue_place_id"], "printed": r["issue_place_printed"], "dl": r["dl_number"],
            "issuer": c["issuer"], "action": c["action"], "actionBy": read_by[key, "action"], "issuerBy": read_by[key, "issuer"], "tradition": c["tradition"],
            "form": c["form"], "formBy": read_by[key, "form"], "dup": key in twice,
            "archive": c["archive"], "editions": c["edition"],
            "regest": texts.get(key, {}).get("regest_hr", ""),
            "en": texts.get(key, {}).get("summary_en", ""), "hr": texts.get(key, {}).get("summary_hr", ""),
            "enDoubt": summary_doubts.get((key, "summary_en")), "hrDoubt": summary_doubts.get((key, "summary_hr")),
            "sumNew": key in from_edition,
            "doubts": doubts.get(key, []), "mentions": mentions.get(key, []),
            "links": links.get(key, []), "prices": prices.get(key, []),
        })
        volumes.setdefault(r["volume_id"], {})[key] = {
            "text": texts.get(key, {}).get("original", ""), "note": r["source_note"],
            "foot": r["footnotes"], "flags": flags.get(key, {}), "walk": walks.get(key),
            "lit": literature.get(key), "dateCheck": dated.get(key),
            "images": images.get(key), "newer": newer.get(key)}

    places = {r["place_id"]: {"name": r["name"], "name_hr": r["name_hr"], "lat": r["lat"], "lon": r["lon"],
                              "certainty": r["certainty"], "precision": r["precision"]}
              for r in con.execute("SELECT * FROM place")}
    write("index.js", "INDEX", {
        "documents": documents, "places": places, "editionsUsed": editions_used,
        "volumes": {r["volume_id"]: {"title": r["title"], "rights": r["rights"], "url": r["source_url"],
                                       "credit": [r["credit_en"], r["credit_hr"]]}
                    for r in con.execute("SELECT * FROM volume")}})
    write("geo.js", "GEO", json.loads((WEB / "geo.json").read_text(encoding="utf-8")))
    for volume, content in volumes.items():
        write(f"{volume}.js", "VOLUME_" + volume.replace("-", "_"), content)
    # a tag that changes with the content, so browsers do not mix old scripts with new pages
    stamp = hashlib.sha1(b"".join(f.read_bytes() for f in sorted(SITE.rglob("*"))
                                  if f.suffix in (".js", ".css"))).hexdigest()[:8]
    for page in (*PAGES, "charter"):
        body = (WEB / "pages" / f"{page}.html").read_text(encoding="utf-8")
        nav = "".join(f'<a class="btn{" on" if p == page else ""}" href="{p}.html" data-i18n="nav_{p}"></a>'
                      for p in PAGES)
        prefs = ('<div class="prefs"><span role="group" data-i18n-aria="theme">'
                 + "".join(f'<button data-theme-set="{v}" data-i18n="theme_{v}"></button>'
                           for v in ("auto", "light", "dark"))
                 + '</span><span role="group" data-i18n-aria="language">'
                 '<button data-lang="hr" lang="hr">HR</button><button data-lang="en" lang="en">EN</button></span></div>')
        scripts = ["data/index.js", "data/geo.js"]
        if page in ("charter", "explorer"):
            scripts += [f"data/{v}.js" for v in volumes]
        scripts += ["js/i18n.js", "js/common.js", f"js/{page}.js"]
        html = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                f'{HEAD_SCRIPT}<title>Codex diplomaticus</title>'
                f'<link rel="stylesheet" href="css/common.css?{stamp}"></head><body>'
                '<header><h1>Codex diplomaticus <small data-i18n="subtitle"></small></h1>'
                f'<nav>{nav}</nav>{prefs}</header>{body}<div id="tip" class="tip"></div>'
                + "".join(f'<script src="{s}?{stamp}"></script>' for s in scripts) + "</body></html>")
        (SITE / f"{page}.html").write_text(html, encoding="utf-8")
    (SITE / "index.html").write_text(
        '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=map.html">',
        encoding="utf-8")
    size = sum(p.stat().st_size for p in SITE.rglob("*") if p.is_file())
    print(f"{len(documents)} charters, {len(places)} places; "
          f"{size / 1e6:.1f} MB -> {SITE}")


if __name__ == "__main__":
    main()
