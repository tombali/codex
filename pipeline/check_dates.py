"""Compare each charter's stored date with its own Latin dating clause.

Usage: python pipeline/check_dates.py
Reads db/codex.sqlite (run 02_build_db.py first) and writes data/review/dates_volNN.csv.
Verdicts: agrees (year and day), year_agrees (no day could be worked out), differs, not_read,
and by_hand_* for those the program cannot read, taken from data/manual/dates_read.csv; also for those it
misreads (»differs«), if the row says »agrees« and its note holds the stored date as YYYY-MM-DD.
A difference is a question to be settled by a person, not proof that the edition is wrong:
the OCR may be at fault, or the rule here. 02_build_db.py flags every `differs`.
"""
import csv
import datetime
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# full stems: "septimo", "octavo" and "decimo" are numbers, not months
MONTHS = ("ian|jan", "febr", "mar[ctz]", "apr", "ma[iy]|mad", "iun|jun", "iul|jul", "aug", "septemb", "octob|octub", "nov[e]mb|nou[e]r?n?b|nouemb", "decemb")
MONTH = r"(?:%s)\w*" % "|".join(MONTHS)
UNITS = {"prim": 1, "secund": 2, "terti": 3, "terci": 3, "quart": 4, "quint": 5, "sext": 6,
         "septim": 7, "octau": 8, "octav": 8, "non": 9, "decim": 10, "undecim": 11, "vndecim": 11,
         "duodecim": 12, "tredecim": 13, "quartodecim": 14, "quintodecim": 15, "quindecim": 15, "sextodecim": 16,
         "septimodecim": 17, "vigesim": 20, "vigessim": 20, "uigesim": 20, "vigesm": 20, "trigessim": 30, "tricešism": 30, "vicesim": 20, "tricesim": 30, "trigesim": 30,
         "tricesym": 30, "trigesym": 30, "trigesin": 30, "tricesin": 30, "tricessim": 30, "trecesim": 30, "tregesim": 30, "quardecim": 14,
         "quadragesim": 40, "quadragessim": 40, "quatragesim": 40, "second": 2,
         "quinquagesim": 50, "vicessim": 20, "quinquagessim": 50, "quinquagesm": 50,
         "sexagesim": 60, "sexagessim": 60, "sexaiesim": 60, "sexagesym": 60,
         "septuagesim": 70, "septuagessim": 70, "septuagesym": 70, "septuagessym": 70, "septuaiesim": 70,
         "octogesim": 80, "octuagesim": 80, "octuagessim": 80, "octogessim": 80, "octagesim": 80, "octuagesym": 80,
         "octoagesim": 80, "ottuagesim": 80, "nonagesim": 90, "nonagessim": 90}
WORD = r"(?:%s)(?:o|a|um|am)(?!s)" % "|".join(sorted(UNITS, key=len, reverse=True))
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
FIXED = {   # feast days, as "month, day"; the more particular name comes first
    r"decoll?a[ct]ionis": (8, 29),               # »decolacionis« (XII/460)
    r"appari[ct]ionis (?:beati|sancti) m[iy]chaelis": (5, 8),
    r"circumcision": (1, 1), r"epi?phani|epyphani": (1, 6), r"pur[ie]ficacion|purification": (2, 2), r"annuncia|annuntia": (3, 25),
    r"(?:beati|sancti) georg": (4, 24), r"philippi et iacobi|philippi et jacobi": (5, 1), r"inven[ct]ionis sancte crucis": (5, 3),
    r"ante portam latinam": (5, 6), r"(?:nativitatis|natiuitatis) beati (?:iohannis|johannis)|(?:iohannis|johannis) baptiste": (6, 24),
    r"petri et pauli": (6, 29), r"(?:beate|sancte) margar": (7, 13), r"magdalen": (7, 22), r"(?:iacobi|jacobi) apostoli": (7, 25),
    r"ad vincula": (8, 1), r"(?:beati|sancti) lauren[ct]i[iy]?\b": (8, 10), r"assum[p]?[ct]ion": (8, 15), r"stephani regis": (8, 20),
    r"bartholome|bartolome": (8, 24), r"(?:nativitatis|natiuitatis) (?:beate |)(?:virginis|uirginis|marie)": (9, 8),
    r"exaltacionis|exaltationis": (9, 14), r"(?:beati|sancti) mat+hei": (9, 21), r"(?:beati|sancti) m[iy]cha?haelis|(?:beati|sancti) michaelis": (9, 29),
    r"luce (?:ewang|evang)": (10, 18), r"s[iy]monis et iude": (10, 28), r"omnium sanctorum": (11, 1),
    r"(?:beati|sancti) em[e]?rici": (11, 5), r"(?:beati|sancti) martini": (11, 11), r"elisabeth|elyzabeth": (11, 19), r"cather|kather": (11, 25),
    r"andree apostoli": (11, 30), r"nicola[iy] (?:confessoris|episcopi)": (12, 6), r"(?:beate|sancte) lucie": (12, 13), r"(?:beati|sancti) valentini": (2, 14),
    r"appari[ct]ionis (?:beati|sancti) m[iy]chaelis": (5, 8), r"johannis et pauli|iohannis et pauli": (6, 26),
    r"brictii|briccii": (11, 13), r"(?:beati|sancti) dion[iy]s": (10, 9), r"(?:beati|sancti) egidii": (9, 1),
    r"urbani pape": (5, 25), r"el[iy]e prophete": (7, 20),
    r"thome apostoli": (12, 21), r"mauri (?:abbatis|confessoris)": (1, 15), r"inuen[ct]ionis corporis|inven[ct]ionis corporis": (8, 3),
    r"(?:sancti|beati) reg\w* (?:ste)?phani": (8, 20), r"viti martiris|uiti martiris": (6, 15),
    r"demetrii martiris|demetrii martyris": (10, 26), r"gregor[iy]?i? pape": (3, 12), r"(?:beati|sancti) galli": (10, 16), r"scolastic|scholastic": (2, 10),
    r"(?:beati|sancti) (?:regis )?(?:ladislai|ladizlai)\b(?! fil)|(?:ladislai|ladizlai) regis": (6, 27), r"vincen[ct]ii": (1, 22), r"cecilie": (11, 22), r"cosme et damiani": (9, 27),
}
MOVABLE = {  # days from Easter Sunday
    # medium quadragesime is the Wednesday after Laetare (X/265 says so); the edition took the one before
    r"medi(?:i|e|um|ane?) quadrag": -18,
    r"reminiscere": -35, r"oculi": -28, r"l[ae]?etare": -21, r"iudica|judica": -14, r"ramis ?palmarum": -7,
    r"as+cension\w*": 39, r"pentecost": 49, r"corporis christi": 60, r"trinitatis": 56,
    r"resurr?ec[ct]ion|pas[cs]h?[ae]\b|passce": 0, r"quasi ?modo": 7,
    r"circumdederunt": -63, r"exsurge|exurge": -56, r"esto michi|esto mihi": -49, r"cinerum": -46,
    r"inuocauit|invocavit": -42, r"misericordias? domini": 14, r"iubilate|jubilate": 21,
    r"cantate": 28, r"[uv]ocem [ij]ocunditatis": 35, r"exaudi\b": 42,
}
FERIA = {"secunda": 0, "tercia": 1, "tertia": 1, "quarta": 2, "quinta": 3, "sexta": 4}   # Monday = 0
# coronations, from which regnal years are counted
EARLIER_POPES = {"Nicholas IV": datetime.date(1288, 2, 22), "Celestine V": datetime.date(1294, 8, 29)}   # only for charters before 1301
POPES = {"Boniface VIII": datetime.date(1295, 1, 23), "Benedict XI": datetime.date(1303, 10, 27),
         "Clement V": datetime.date(1305, 11, 14), "John XXII": datetime.date(1316, 9, 5),
         "Benedict XII": datetime.date(1335, 1, 8), "Clement VI": datetime.date(1342, 5, 19),
         "Innocent VI": datetime.date(1352, 12, 30), "Urban V": datetime.date(1362, 11, 6),
         "Gregory XI": datetime.date(1371, 1, 5), "Urban VI": datetime.date(1378, 4, 18),
         "Clement VII (Avignon)": datetime.date(1378, 10, 31), "Boniface IX": datetime.date(1389, 11, 9),
         "Benedict XIII (Avignon)": datetime.date(1394, 10, 11), "Innocent VII": datetime.date(1404, 11, 11),
         "Gregory XII": datetime.date(1406, 12, 19), "Alexander V (Pisa)": datetime.date(1409, 7, 7),
         "John XXIII (Pisa)": datetime.date(1410, 5, 25), "Martin V": datetime.date(1417, 11, 21)}


def easter(year):
    """Julian calendar, as used then."""
    a, b, c = year % 4, year % 7, year % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month, day = divmod(d + e + 114, 31)
    return datetime.date(year, month, day + 1)


def weekday(date):
    """Day of the week of a Julian date (Monday = 0)."""
    gap = date.year // 100 - date.year // 400 - 2
    return (date + datetime.timedelta(days=gap)).weekday()


def roman(text):
    total = 0
    for i, letter in enumerate(text):
        value = ROMAN[letter]
        total += -value if any(ROMAN[n] > value for n in text[i + 1:i + 2]) else value
    return total


def number(text):
    """"decimo nono", "XIIII.", "23" -> int."""
    text = text.strip(" .⁰°")
    if text.isdigit():
        return int(text)
    if re.fullmatch(r"(?:XC)?[IVXL]+|XC", text):               # XC: the 1390s
        return roman(text)
    total, rest = 0, text.lower().replace(" ", "")
    while rest:
        for stem in sorted(UNITS, key=len, reverse=True):
            found = re.match(stem + r"(?:o|a|um|am)", rest)
            if found:
                total, rest = total + UNITS[stem], rest[found.end():]
                break
        else:
            return None
    return total or None


def month_of(word):
    return next((i for i, pattern in enumerate(MONTHS, 1) if re.match(pattern, word.lower())), None)


def year_of(clause, stored=None):
    """The year in the clause; the 1200s are looked for only where the stored year is not later than 1300, so that
    an older charter quoted in a clause does not count."""
    clean = re.sub(r"\(!\)|[\[\]]", "", clause)                    # "trige[simo quinto]"
    clean = re.sub(r"(?<=[CX])[0-9⁰°º^()]+", " ", clean)           # superscript o read as a figure
    clean = re.sub(r"[⁰°º\"*'\[\]|^]+", " ", clean).replace("-", "").replace("G", "C")
    clean = re.sub(r"(?<=[VI])L\b", "I", clean)                  # OCR: "VIIL" for "VIII" (XL is 40)
    found = re.search(r"(?:\bM(?:mo)?[\s.,]{0,3}CCC|millesimo\W+(?:trecentess?imo|tricentesimo|CCC)|\bM\.?\s+trecentesimo"
                      r"|\banno ab incarnatione eiusdem trecentesimo)", clean)
    century = 1300
    if not found and stored and stored <= 1300:
        found = re.search(r"\bM(?:mo)?[\s.,]{0,3}CC(?!C)|millesimo\W+(?:duc+entess?imo|CC(?!C))|\banno\W+(?:\w+\W+){0,3}ducentess?imo", clean)
        century = 1200
    if found:
        rest, total, words = clean[found.end():], 0, False
        while True:
            # number words in any case: "M°CCC°XXXmo Septimo" (X/236)
            piece = re.match(r"[\s.,]*(?:mo|om)?[\s.,0]*(?:((?:XC)?[XLVI]+|XC)(?:mo|o|to)?(?![a-z])|((?i:%s)))" % WORD.replace("(?!s)", ""), rest)
            if not piece:
                break
            value = number(piece.group(1) or piece.group(2))
            # tens may be followed by units ("XX. V.", "MCCCX nono"); after units the date is over
            if total and "," in piece.group(0):               # "tricesimo, quinto idus": the day
                after = rest[piece.end():].lstrip(" .")
                if total % 10 or re.match(r"(?i)(?:idus|kal|non|die|mens|feria)", after) or not after[:1] in ("", "."):
                    break
            teen = words and (piece.group(2) or "").lower().startswith("decim")        # "quarto decimo"
            if value is None or (total % 10 and not teen):
                break
            total, words, rest = total + value, bool(piece.group(2)), rest[piece.end():]
        return century + total
    found = re.search(r"\banno(?: domini| dominice incarnationis)?\W+(1[23]\d\d)\b|\b(13\d\d)\.?$", clean)
    return int(found.group(1) or found.group(2)) if found else None


def day_of(clause, year):
    """(month, day) from the clause, or None."""
    low = re.sub(r"[⁰°º\[\]|]", "", clause).lower()
    low = low.replace("villi", "viiii").replace("viil", "viii").replace("antefest", "ante fest")
    low = re.sub(r"\bcalend", "kalend", low)
    low = low.replace("idibus", "idus").replace("kalendis", "kalendas").replace("nonis ", "nonas ")
    low = re.sub(r"(?<=[xvi])l\b(?=[.,]? (?:kal|id|non))", "i", low)
    low = re.sub(r"(?<=[ivx\d]), (?=kal|idus|nonas)", " ", low)
    low = re.sub(r"(\bdie [ivxl]{1,6}), (?=%s)" % MONTH, r"\1 ", low)           # "die XVIII, iunii" (XI/155)
    low = re.sub(r"\bdie penultimo (?:mensis )?(%s)" % MONTH, lambda m: "die %s %s" % (
        {1: "trigesimo", 2: "vigesimo septimo", 3: "trigesimo", 4: "vigesimo nono", 5: "trigesimo", 6: "vigesimo nono",
         7: "trigesimo", 8: "trigesimo", 9: "vigesimo nono", 10: "trigesimo", 11: "vigesimo nono", 12: "trigesimo"}[month_of(m.group(1))],
        m.group(1)), low)
    n = r"([ivxl]+(?![a-z])\.?|\d{1,2}\.?|(?:%s\s?){1,2})" % WORD
    figure = lambda s: number(s.upper() if re.fullmatch(r"[ivxl]+\.?", s) else s)

    found = re.search(r"\b(?:%s\s+)?(?:die\s+)?(kalendas|kal\.|nonas|idus|ydus)\s+(%s)" % (n, MONTH), low)
    if found:
        count = figure(found.group(1)) if found.group(1) else 2 if re.search(r"pridie " + found.group(2), low) else 1
        month = month_of(found.group(3))
        late = month in (3, 5, 7, 10)
        if count and month:
            if found.group(2).startswith("kal"):
                if count == 1:
                    return month, 1
                # in a leap year the added day doubles VI kal. Martii, so earlier days do not move
                base_year = year - 1 if month == 3 and year % 4 == 0 and count >= 6 else year
                day = datetime.date(base_year, month, 1) - datetime.timedelta(days=count - 1)
                return day.month, day.day
            anchor = (7 if late else 5) if found.group(2) == "nonas" else (15 if late else 13)
            return month, anchor - count + 1
    found = (re.search(r"die\s+%s\s*(intrante|exeunte)?\s*(?:mens[ei]s?\s+)?(%s)\s*(intrante|exeunte)?" % (n, MONTH), low)
             or re.search(r"mens[ei]s?\s+(%s),?\s+die\s+%s\s*(intrante|exeunte)?" % (MONTH, n), low))
    if found:
        if found.re.pattern.startswith("die"):
            count, month, way = figure(found.group(1)), month_of(found.group(3)), found.group(2) or found.group(4)
        else:
            count, month, way = figure(found.group(2)), month_of(found.group(1)), found.group(3)
        if count and month:
            if way == "exeunte":
                last = (datetime.date(year, month % 12 + 1, 1) - datetime.timedelta(days=1)).day
                return month, last - count + 1
            return month, count
    found = re.search(r"die\s+(?:ultimo|vltimo)\b|\b(?:ultimo|vltimo)\s+(?:die\s+)?mensis", low)
    month = re.search(r"\b(%s)" % MONTH, low)
    if found and month:
        m = month_of(month.group(1))
        return m, (datetime.date(year, m % 12 + 1, 1) - datetime.timedelta(days=1)).day
    if not re.search(r"fest|oct[ao][uv]|dominic|feria|crastino|vigilia|quinden|sabbato|passce|pas[cs]he", low):
        return None
    base = None
    for pattern, (month, day) in FIXED.items():
        if re.search(pattern, low):
            base = datetime.date(year, month, day)
            break
    if not base:
        for pattern, offset in MOVABLE.items():
            if re.search(pattern, low):
                base = easter(year) + datetime.timedelta(days=offset)
                break
    if not base:
        return None
    if re.search(r"\boct[ao][uv](?:is|as|a|arum)\b", low):
        base += datetime.timedelta(days=7)
    elif re.search(r"\bquinden", low):
        base += datetime.timedelta(days=14)
    later = re.search(r"\b((?:%s\s?){1,2}) die (?:festi|diei|quinden|octav|octau)" % WORD, low)
    if later:
        base += datetime.timedelta(days=number(later.group(1)) - 1)
    near = re.search(r"(?:feria\s+(\w+)|(secunda|tercia|tertia|quarta|quinta|sexta)\s+feria|(sabbato)|(dominic[ao]))[\w\s]*?\b(ante|post)\b", low)
    if near:
        named = near.group(1) or near.group(2)
        target = 5 if near.group(3) else 6 if near.group(4) else FERIA.get(named)
        if target is None:
            return None
        step = 1 if near.group(5) == "post" else -1
        base += datetime.timedelta(days=step)
        while weekday(base) != target:
            base += datetime.timedelta(days=step)
    elif re.search(r"\b(?:in crastino|sequenti die)\b", low):
        base += datetime.timedelta(days=1)
    elif re.search(r"\bin (?:vigilia|profesto)\b", low):
        base -= datetime.timedelta(days=1)
    elif re.search(r"\b(?:ante|post)\b(?! portam)", low):
        return None
    return base.month, base.day


def clause_of(text):
    """The charter's own date: the opening protocol, else the last Datum / Actum."""
    opening = re.search(r"(?i)\banno\W+(?:ab? )?(?:eius(?:dem)? )?(?:incarna|domini|nativitat|natiuitat)", text[:260])
    if opening:
        return text[opening.start():opening.start() + 220].split("Temporibus")[0].split("regnante")[0]
    ends = [m.start() for m in re.finditer(r"\b(?:Datum|Data|Dat\.|Actum)\b", text)]
    for at in reversed(ends):
        clause = text[at:at + 260]
        if re.search(r"(?i)anno|kal|idus|nonas|die|festo|feria", clause) and not clause.startswith("Actum est hoc"):
            return clause
    return text[-220:]


def judge(text, year, month, day, ranged=False):
    clause = clause_of(text)
    read = year_of(clause, year)
    # "pontificatus nostri anno nono"; a letter dated at the curia may say only "anno sexto"
    pope = re.search(r"pontificatus[^,]{0,45}? anno (\w+(?: \w+)?)", clause)
    if not pope and re.match(r"Dat\w* (?:Av|Au|Later|Anagn|Pictav|apud)", clause):
        pope = re.search(r"\banno (?!domini|nativ|natiu|incarn|ab )(\w+(?: \w+)?)", clause[:160])
    if read is None and pope and year:
        # a papal letter: the regnal year fixes the calendar year once the pope is known
        count = None
        for figure in (pope.group(1), pope.group(1).split()[0]):     # "decimo septimo", else one word
            count = count or number(figure.upper() if re.fullmatch(r"[ivx]+", figure) else figure.replace("L", "I"))
        when = day_of(clause, year)
        if count and when:
            stored = datetime.date(year, *when)
            starts = [start for start in [*POPES.values(), *(EARLIER_POPES.values() if year <= 1300 else ())]
                      if start.replace(year=start.year + count - 1) <= stored < start.replace(year=start.year + count)]
            if not starts:
                return "differs", f"regnal year {count} does not fit {year}", clause
            read = year
    when = day_of(clause, read or year) if (read or year) else None
    found = " ".join(x for x in (f"year {read}" if read else "", f"day {when[1]}.{when[0]}." if when else "") if x)
    if read is None and when is None:
        return "not_read", found, clause
    # years beginning on 25 March (or at Christmas) put some dates in another year
    early = month is not None and (month, day or 1) <= (3, 25)
    year_ok = read is None or read == year or (early and read == year - 1) or (month == 12 and day and day >= 25 and read == year + 1)
    day_ok = when is None or when == (month, day) or ranged
    if not year_ok or (when and month and day and not day_ok):
        return "differs", found, clause
    return ("agrees" if when and day and read else "year_agrees" if read else "day_agrees"), found, clause


INDICTIONS = {"prima": 1, "secunda": 2, "tertia": 3, "tercia": 3, "quarta": 4, "quinta": 5, "sexta": 6,
              "septima": 7, "octava": 8, "octaua": 8, "nona": 9, "decima": 10, "undecima": 11, "duodecima": 12,
              "tertiadecima": 13, "terciadecima": 13, "quartadecima": 14, "quintadecima": 15,
              "i": 1, "ii": 2, "iii": 3, "iv": 4, "iiii": 4, "v": 5, "vi": 6, "vii": 7, "viii": 8, "ix": 9,
              "x": 10, "xi": 11, "xii": 12, "xiii": 13, "xiv": 14, "xiiii": 14, "xv": 15}


def indiction_misfit(text, year, month):
    """The stated indiction, if it does not fit the stored year: a sign of another year style or a slip.

    Only the opening and the end are read, so that indictions of documents quoted inside are left out.
    """
    for part in (text[:350], text[-300:]):
        low = re.sub(r"[\[\]]", "", part.lower())                      # "quarta [deci ma" (XI/190)
        hit = re.search(r"\bin?di[ct]\w*\.?[ ,]+(\w+(?: ?deci ?m\w)?)", low)
        if hit:
            word = hit.group(1).replace(" ", "")
            after = re.match(r" (prima|secunda|tercia|tertia|quarta|quinta)\b", low[hit.end():])
            if word == "decima" and after:                             # "decima tercia" (XI/172)
                word = after.group(1) + "decima"
            stated = INDICTIONS.get(word) or (int(word) if word.isdigit() else None)
            if stated and stated <= 15:
                from_january = (year + 2) % 15 + 1
                allowed = {from_january}
                if month is None or month >= 9:
                    allowed.add(from_january % 15 + 1)
                return None if stated in allowed else stated
    return None


def main():
    con = sqlite3.connect(ROOT / "db" / "codex.sqlite")
    rows = con.execute("""SELECT d.document_id, d.year, d.month, d.day, d.date_text, t.body
                          FROM document d LEFT JOIN text t ON t.document_id = d.document_id AND t.kind = 'original'
                          ORDER BY d.document_id""").fetchall()
    cyrillic = {r[0] for r in con.execute("SELECT document_id FROM text_flag WHERE reason='cyrillic_text_unreliable'")}
    with (ROOT / "data" / "manual" / "dates_read.csv").open(encoding="utf-8", newline="") as f:
        by_hand = {r["id"]: r for r in csv.DictReader(f)}
    out = {}
    for doc, year, month, day, date_text, text in rows:
        if not text or doc in cyrillic:
            verdict, found, clause = "not_read", "", ""
        else:
            try:
                verdict, found, clause = judge(text, year, month, day, "—" in date_text)
            except ValueError:
                verdict, found, clause = "not_read", "impossible date in the clause", clause_of(text)
        wrong = indiction_misfit(text, year, month) if text and year and doc not in cyrillic else None
        if wrong:
            verdict, found = "differs", f"{found}; indiction {wrong} does not fit {year}".strip("; ")
        stored = f"{year}-{month or 0:02d}-{day or 0:02d}"
        if verdict == "not_read" and doc in by_hand:      # what a reading of the whole text found
            verdict, found = "by_hand_" + by_hand[doc]["result"], by_hand[doc]["note"]
        # the program misread the clause: only while the note names the date stored now, so a later change asks again
        elif verdict == "differs" and doc in by_hand and by_hand[doc]["result"] == "agrees" and stored in by_hand[doc]["note"]:
            verdict, found = "by_hand_agrees", by_hand[doc]["note"]
        out.setdefault(doc[4:6], []).append(
            {"id": doc, "stored": stored, "date_line": date_text, "from_text": found,
             "verdict": verdict, "clause": clause.strip()[:220]})
    for volume, lines in out.items():
        path = ROOT / "data" / "review" / f"dates_vol{volume}.csv"
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(lines[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(lines)
        counts = {}
        for line in lines:
            counts[line["verdict"]] = counts.get(line["verdict"], 0) + 1
        print(f"volume {volume}: {counts}")


if __name__ == "__main__":
    main()
