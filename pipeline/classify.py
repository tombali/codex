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
    ("Zadar", r"(?:u|«) Za[dä]r|gubern\. u Zaaru|arkivu zadarsk|ti Zadru|zadarsk\w+ ark|Zadru sign|Libri di Spalat|knjige spljetske u gubern"),
    ("Zagreb", r"Lib(?:er)?\.? stat\w*[.,]? cap\w*\.? Zagrab|Statuta capituli Zagrab|Acta cap\.? antiqua|arkivu kapt\. fasc|jugo\w*\.? akademij|u -?Zagreb|Zagrebu|eppatus\.? ?Zagr|(?<!listine )(?<!listina )(?<!prijepisa )(?<!prijepis )kaptola zagreba|jugoslav\w*[.,]* akad|(?<!Vjesnik )(?<!Vjesnik kr\. )zem\w*\.? arkiv|grada Zagreba|ark\.? Zagreb|ark\. kaptola Zagreb|arkivi*u? zagr|arkivu kaptola zagr|ark\. nadb|nadbiskupije zagreb"),
    ("Budapest", r"Budim ?[pb]e|u Bpe[šs]t|u Budi\b|ug(?:ar)?\w*\.? (?:narod\w*\.? |dr.\w*[.,]? )(?:muzej|arkiv)|M\. ?O\. ?D\. ?L\."),
    ("Dubrovnik", r"dubrova[čc]k|aubrova[čc]|Dubrovnik|Reformationes|Diversa cancellariae|L[ei]tt?er ?e\W+(?:e )?commission[ie]"), ("Trogir", r"u Trogiru|trogirsk"),
    ("Split", r"Splje|(?<!knjige )spljetsk"),
    ("Vatican or Rome", r"Bibl\w*\.? ?Vatic|Tabul\w*\. Vatic|Urbani V\. Reg|\b[Il]z reg: an|\blz reg\. an|Biblioteka [Vv]atik|Arch(?:iv|ivum)?\.? ?Vatic|[Cc]od(?:ex|ice)?\.? (?:[Vv]atic|[Vv]atik|no\. ?[34]\d{3})"
                        r"|vatikansk|u Rimu|Reg\.? ?[Ss]uppl|\b[Ee] reg\. ann|\b[Ii]s reg\. an|Reg(?:istr)?\.? ?Vat|Papi Avignonesi|Benefici\w*\.? ?coll|Reg\.? ?st[iu]p+l|arhiv\w* apost|archiva apost|[Ii]z [Rr]eg\.|reg\. orig|[Ii]z [Aa]rm|Collectoria"),
    ("Venice", r"u Mlecima|u Veneciji|mleta[čc]k\w+ dr.avn|Archivio di Stato in Venec"), ("Vienna", r"arkiv\w* (?:ratnog ministarstva )?u Be[čc]u"),
    ("Naples (Angevin registers)", r"Reg\.? ?Ang|Regist?ri Angioini|reg\. Siclae|magnae curiae regiae Neapol|napuljsk\w+ ark"),
    ("Posedarje (Begna family)", r"Po ?se ?dar|grof\w*\.? Begn"), ("Körmend (Batthyány family)", r"K[öo]rmend"),
    ("Eisenstadt (Esterházy family)", r"[ŽZ]el[jy]eznom"), ("Hvar", r"u Hvaru"), ("Šibenik", r"(?:u|«) [ŠS]ibeniku"),
    ("Varaždin", r"Vara.dinu|grada Vara"), ("Other", r"Koprivnic|Trsatu|grada[čc]kom|po.unsk|arkivu (?:grof|knez)(?!\w*\.?[^.:;]*(?:Begn|K[öo]rmend|[ŽZ]eljeznom))|obitelji|ljubljansk|u Ljubljani|grada Kri[žz]ev|Jelen\w* Kor|Ljubel[šs]|[Tt]uropolj|Feri[ćc]a|Festeti|trako[šs]|Zichy u|Zs[ée]ly|u Senju|Krapin|Trgu kod Ozlja|u Pagu|pa[šs]k\w+\)?$|op[ćc]ine pa[šs]k|Marcalt|Bornemis|comun di Firenze|Archivio comm\w*\.? u Ankoni|samostanu Malobra[ćc]ana u Krku|K[áa]rolyi u Pe[šs]ti|vesprimsk\w+ kaptolsk"),
]
# What the printed text rests on. Statements about a manuscript come first; a printed work only if none.
TRADITIONS = [
    ("Copy or transcript", r"Nalazi se u (?:listini|potvrdi|prijepisu)|\b[Pp]rijepis|\b[Pp]repis(?:[au]|ao)\b|[Dd]oslovni izvadak|[Ii]zvadak iz|[Ss]avremena potvrda|I[zs] (?:(?:origin|izvorn)\w*,? )?(?:potvrd|listin|osud)|I[zs] kotarnog lista|[Kk]opi[jay]|prepisu|E transumpto"
                          r"|I[zs] (?:original\w*,?\.? )?(?:pisma\b|izvje[šs]|uvodnic|notarsk\w* isprav)"),
    ("Original", r"\bOri[gq]i?nal(?!\w* (?:not\. |ovjerovljenog |\w+\. )?(?:prijepis|potvrde ))|\boriginala u\b|\bDva originala\b|\bIzvornik na (?:papiru|pergam)"),
    ("From a register", r"Reg\.? ?Ang|Regist?ri Angioini|[Ii]z [Rr]eg\b|[Rr]eg\. (?:orig|an\.)|reg\. Siclae|Registr\. bullarum"
                        r"|Papi Avignonesi|Reg\.? ?[Ss]uppl|Reg\.? ?st[iu]p+l|Benefici\w*\.? ?[Cc]oll|L[ei]tt?er ?e\W+(?:e )?commission[ie]|Libri di Spalat[oi]|\b[Ee] reg\. ann|\b[Ii]s reg\. an|Testamenta [Nn]otari|[Ee]x [Rr]egistro|Reformationes|Lib(?:ri?|er) reformationum|\bCom\.? (?:[Tt]\.? ?)?VII\b|Cop\. de Com|Diver ?sa cancellariae|Diver ?sa notariae|Capitoli del comun"),
    ("From a manuscript book", r"Liber priv|\b[Ii]z ruk\.|Act\. et dipl\. fam|Liber stat|[Ii]z kodeksa|Privileg\.?,? monaster|Liber acclavatus|[Cc]od(?:ex|ice|\.)? (?:[Vv]atic|[Vv]atik|no\. ?\d{4})"
                               r"|[Rr]ukopis|Notae Joannis Lucii|Lucio Notae|Bartoli Zbornik|Ru[iy][ćc]h?:? R[ei]f+lessioni|Desc\w*\.? della mensa|Collectio Heven|Hevenesi T(?:om)?\b|(?<!Libellus )Policorion\.? [lp]\. ?\d|notar\w*[.,]? knjig|knjiga \d+\. br|Zbornik Bar ?toli|Bibl\w*\.? ?Vatic|breviar"),
]
PRINTED = (r"Luci|Far ?lati?|Fej|Theiner|Wenzel|Tkal[čc]|Thall|Miklosich|Koller|Eubel|G[ée]res|Kukulj|Monum?\.|Monn?um|"
           r"Nagy|Laszowski|Ljubi|Raynald|Sbaralea|Batthy|Kerc?selich|Muratori|Statuta|Wadding|Bremond|Bullarium|Cod\.? dipl|v[áa]rmegye|Pray|Katona|Pu[čc]i|Starine|Smi[čc]iklas|Bull?ett?ino|Zichy|Sladovi")
EDITIONS = [
    ("Fejér", r"Fej"), ("Wenzel", r"Wenzel"), ("Tkalčić", r"Tkal[čc]"),
    ("Lučić (Lucius)", r"Luci"), ("Farlati", r"Far ?lati"), ("Theiner", r"Theiner"),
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
    # a transcript or confirmation that survives only in a cartulary: the text is read from the codex
    in_codex = (re.search(r"\b(?:[Ii][zs]|u) (?:kodeks\w*|Liber priv)", source_note)
                and not re.search(TRADITIONS[1][1], source_note))
    # Lucius's »Note chronologiche« are his manuscript notes, like »Notae Joannis Lucii«, unless his printed Memorie is cited too
    lucius_notes = re.search(r"Not(?:a|ae|e) chronolog", source_note) and not re.search(r"Mem\w*\.? di Tra", source_note)
    yield "tradition", (("From a manuscript book" if in_codex else earliest(TRADITIONS, source_note))
                        or ("From a manuscript book" if lucius_notes else None)
                        or ("From a printed work" if re.search(PRINTED, source_note) else "unknown"))
    yield "archive", earliest(ARCHIVES, source_note, re.I) or "unknown"
    for label, pattern in EDITIONS:
        if re.search(pattern, source_note):
            yield "edition", label
