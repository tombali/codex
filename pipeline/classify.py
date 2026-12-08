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
ARCHIVES = [
    ("Zadar", r"u Zadr"), ("Zagreb", r"u -?Zagreb|Zagrebu"), ("Budapest", r"Budim ?pe"),
    ("Dubrovnik", r"dubrova[čc]k"), ("Trogir", r"u Trogiru|trogirsk"), ("Split", r"Splje|spljetsk"),
    ("Vatican or Rome", r"vatikan|Vatican|u Rimu"), ("Venice", r"u Mlecima|u Veneciji"),
    ("Vienna", r"u Be[čc]u"), ("Naples (Angevin registers)", r"Reg\. Ang"),
]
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


def classify(regest, source_note):
    """Yield (kind, value) pairs."""
    yield "issuer", first(ISSUERS, regest.strip(" »\"'.,"), at_start=True) or "unclassified"
    yield "action", first(ACTIONS, regest) or "unclassified"
    if re.search(r"\b[Pp]rijepis|[Ii]z potvrd|[Ii]z originalnog prijepisa|[Kk]opij|prepisu", source_note):
        yield "tradition", "Copy or transcript"
    elif re.search(r"\bOri[gq]i?nal", source_note):
        yield "tradition", "Original"
    else:
        yield "tradition", "unknown"
    yield "archive", first(ARCHIVES, source_note) or "unknown"
    for label, pattern in EDITIONS:
        if re.search(pattern, source_note):
            yield "edition", label
