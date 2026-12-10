"""Rule-based classification from the editor's Croatian summary and source note.

Every value is a guess by rule (method 'rule', status 'open') unless
data/manual/classification_overrides.csv records a reading: method 'machine'
(summary read by Claude, unreviewed) or blank/'human' (confirmed). The action
rules are only a first guess for a new volume. Used by 02_build_db.py. 'unclassified' / 'unknown' are real answers, not failures.
"""
import re

# First match wins; tested against the START of the summary (who is acting).
ISSUERS = [
    ("Pope or papal legate", r"(?:papa|papin|papinski|kardinal|klement|bonifacij|benedikt|ivan xxii|gentil)"),
    ("Chapter", r"(?:pred )?(?:\w+ )?(?:kaptol|\w+(?:ski|sko|skim|skom) kaptol)"),
    ("King or queen", r"(?:karlo|kralj|kraljica|stjepan uroš|andrija|ladislav kralj)"),
    ("Ban or magnate", r"(?:\w+ ban\b|ban |knez|knezovi|babonić|mladin|juraj bribirski)"),
    ("Bishop or archbishop", r"(?:pred )?(?:fr\. )?(?:\w+ )?(?:\w+ )?(?:biskup|nadbiskup|patrijar)"),
    ("Monastery or friars", r"(?:pred )?(?:\w+ )?(?:samostan|opat|opatic|redovnic|prior)"),
    ("Town or commune", r"(?:vijeće|općina|gradjani|građani|dubrovčani|trogirani|zadrani|splećani|knez i općina)"),
]
# Stems must start a word: "kupi" also sits inside "biskupima" and "nadbiskupu".
ACTIONS = [
    ("Sale or purchase", r"\b(?:ras)?(?:prodaj|prodav|prodad|proda[lnjv]|kupu|kupi|kupo|otkup|dražb)"),
    ("Confirmation or transcript", r"\b(?:potvr[dđ]|prepis|prijepis)"),
    ("Donation or grant", r"\b(?:daruj|darov|poklanja|poklon|obdaruj|nadaruj)"),
    ("Lease or pledge", r"\b(?:zakup|zalog|zalaž|založ|najam|najm|unajm|iznajm)"),
    ("Family, dowry or will", r"\b(?:miraz|oporu[kčc])"),
    ("Dispute or settlement", r"\b(?:parni[cč]|presu[dđ]|nagod|nagadj|izmir|tužb|tuži|prosvje[dđ]|spor\b|spora|sporu)"),
    ("Order or mandate", r"\b(?:nalaž|nalog|zapovijed|nare[dđ])"),
]
# Where the manuscript is. The editor names the source used first, so the earliest mention wins.
# "Monum. Vaticana" is a printed edition and must not count as the Vatican archive. "listine kaptola zagrebačkog"
# names the issuer of a transcript, not the archive; "Vjesnik kr. zem. arkiva" is a journal (X/265, X/287).
ARCHIVES = [
    ("Zadar", r"u Za[dä]r|ti Zadru|zadarsk\w+ ark"),
    ("Zagreb", r"Liber stat\w*[.,]? cap\w*\.? Zagrab|u -?Zagreb|Zagrebu|eppatus\.? ?Zagr|(?<!listine )kaptola zagreba|jugoslavensk\w+ akademij|(?<!Vjesnik )(?<!Vjesnik kr\. )zem\w*\.? arkiv|grada Zagreba|ark\.? Zagreb|arkivi*u? zagr|arkivu kaptola zagr|ark\. nadb"),
    ("Budapest", r"Budim ?[pb]e|u Budi\b|ugar\w*\.? (?:narod\w*\.? |dr.avn\w+ )(?:muzej|arkiv)"),
    ("Dubrovnik", r"dubrova[čc]k|Reformationes|Diversa cancellariae"), ("Trogir", r"u Trogiru|trogirsk"),
    ("Split", r"Splje|spljetsk"),
    ("Vatican or Rome", r"Bibl\w*\.? ?Vatic|Biblioteka [Vv]atik|Arch(?:iv|ivum)?\.? ?Vatic|[Cc]od(?:ex|ice)?\.? (?:[Vv]atic|[Vv]atik|no\. ?[34]\d{3})"
                        r"|vatikansk|u Rimu|Reg(?:istr)?\.? ?Vat|Papi Avignonesi|arhiv\w* apost|archiva apost|[Ii]z [Rr]eg\.|reg\. orig|[Ii]z [Aa]rm|Collectoria"),
    ("Venice", r"u Mlecima|u Veneciji|mleta[čc]k\w+ dr.avn"), ("Vienna", r"arkiv\w* u Be[čc]u"),
    ("Naples (Angevin registers)", r"Reg\.? ?Ang|Regist?ri Angioini|reg\. Siclae|magnae curiae regiae Neapol|napuljsk\w+ ark"),
    ("Posedarje (Begna family)", r"Po ?se ?dar|grofova Begna"), ("Körmend (Batthyány family)", r"K[öo]rmend"),
    ("Eisenstadt (Esterházy family)", r"[ŽZ]eljeznom"), ("Hvar", r"u Hvaru"), ("Šibenik", r"u [ŠS]ibeniku"),
    ("Varaždin", r"Vara.dinu|grada Vara"), ("Other", r"Koprivnic|Trsatu|grada[čc]kom|po.unsk|arkivu (?:grof|knez)(?![^.:;]*(?:Begna|K[öo]rmend|[ŽZ]eljeznom))|obitelji|ljubljansk|[Tt]uropolj|Feri[ćc]a|Festeti|trako[šs]"),
]
# What the printed text rests on. Statements about a manuscript come first; a printed work only if none.
TRADITIONS = [
    ("Copy or transcript", r"\b[Pp]rijepis|I[zs] (?:originaln\w+ )?(?:potvrd|listin)|[Kk]opi[jay]|prepisu|E transumpto"),
    ("Original", r"\bOri[gq]i?nal(?!\w* (?:not\. |ovjerovljenog |\w+\. )?(?:prijepis|potvrde ))|\boriginala u\b"),
    ("From a register", r"Reg\.? ?Ang|Regist?ri Angioini|[Ii]z [Rr]eg\b|[Rr]eg\. (?:orig|an\.)|reg\. Siclae|Registr\. bullarum"
                        r"|Papi Avignonesi|[Ee]x [Rr]egistro|Reformationes|Libri reformationum|Diversa cancellariae"),
    ("From a manuscript book", r"Liber priv|Liber stat|[Ii]z kodeksa|Privileg\.?,? monaster|Liber acclavatus|[Cc]od(?:ex|ice|\.)? (?:[Vv]atic|[Vv]atik|no\. ?\d{4})"
                               r"|rukopis|Notae Joannis Lucii|Zbornik Bar ?toli|Bibl\w*\.? ?Vatic"),
]
PRINTED = (r"Luci|Farlati|Fej|Theiner|Wenzel|Tkal[čc]|Thall|Miklosich|Koller|Eubel|G[ée]res|Kukulj|Monum?\.|Monn?um|"
           r"Nagy|Laszowski|Ljubi|Raynald|Sbaralea|Batthy|Kerc?selich|Muratori|Statuta|Wadding|Pray|Katona|Pu[čc]i|Starine|Smi[čc]iklas")
EDITIONS = [
    ("Fejér", r"Fej"), ("Wenzel", r"Wenzel"), ("Tkalčić", r"Tkal[čc]"),
    ("Lučić (Lucius)", r"Luci"), ("Farlati", r"Farlati"), ("Theiner", r"Theiner"),
    ("Kukuljević", r"Kukulj"),
]


def first(rules, text, at_start=False):
    for label, pattern in rules:
        if (re.match if at_start else re.search)(pattern, text, re.I):
            return label
    return None


def earliest(rules, text, flags=0):
    """The label whose pattern matches nearest the start of the text."""
    hits = [(m.start(), i, label) for i, (label, pattern) in enumerate(rules) if (m := re.search(pattern, text, flags))]
    return min(hits)[2] if hits else None


def classify(regest, source_note):
    """Yield (kind, value) pairs."""
    yield "issuer", first(ISSUERS, regest.strip(" »\"'.,"), at_start=True) or "unclassified"
    yield "action", first(ACTIONS, regest) or "unclassified"
    # a receipt ("potvrdjuje da je primio") is not a confirmation of an older act
    if re.search(r"\b[Pp]r(?:e|ije)pis", regest):
        yield "form", "Transcript"
    elif re.search(r"\bpoto?r?v?r?[dđ]ju", regest) and not re.search(r"\bda (?:je|su) ", regest):
        yield "form", "Confirmation"
    else:
        yield "form", "New act"
    yield "tradition", (earliest(TRADITIONS, source_note)
                        or ("From a printed work" if re.search(PRINTED, source_note) else "unknown"))
    yield "archive", earliest(ARCHIVES, source_note, re.I) or "unknown"
    for label, pattern in EDITIONS:
        if re.search(pattern, source_note):
            yield "edition", label
