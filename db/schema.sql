-- Rebuilt from data/ by pipeline/02_build_db.py. Never edit the database by hand.
PRAGMA foreign_keys = ON;

CREATE TABLE volume (
    volume_id   TEXT PRIMARY KEY,          -- cdc-08
    title       TEXT NOT NULL,
    year_from   INTEGER,
    year_to     INTEGER,
    rights      TEXT NOT NULL,             -- as marked by the holding library
    source_url  TEXT,
    credit_en   TEXT NOT NULL,             -- editors, as on the title page
    credit_hr   TEXT NOT NULL
);

CREATE TABLE place (
    place_id    TEXT PRIMARY KEY,          -- persistent, never renumbered
    name        TEXT NOT NULL,             -- English
    lat         REAL,
    lon         REAL,
    certainty   TEXT NOT NULL,             -- reviewed | unreviewed | unlocated
    coord_source TEXT,
    precision   TEXT NOT NULL DEFAULT 'point' CHECK (precision IN ('point', 'area')),
    name_hr     TEXT NOT NULL
);

CREATE TABLE document (
    document_id  TEXT PRIMARY KEY,         -- cdc-08-0010
    volume_id    TEXT NOT NULL REFERENCES volume,
    number       INTEGER NOT NULL,
    printed_page INTEGER,
    pdf_page     INTEGER NOT NULL,
    date_text    TEXT,
    year         INTEGER,
    month        INTEGER CHECK (month BETWEEN 1 AND 12),
    day          INTEGER CHECK (day BETWEEN 1 AND 31),
    issue_place_printed TEXT,
    issue_place_id TEXT REFERENCES place,
    dl_number    TEXT,                     -- first Hungarian National Archives DL number cited
    source_note  TEXT,                     -- archive and earlier editions, as printed
    footnotes    TEXT,
    flags        TEXT                      -- parser warnings awaiting review
);

CREATE TABLE text (
    document_id TEXT NOT NULL REFERENCES document,
    kind        TEXT NOT NULL CHECK (kind IN ('original', 'original_cdc', 'regest_hr', 'summary_en', 'summary_hr', 'translation_en', 'translation_hr')),
    body        TEXT NOT NULL,
    method      TEXT NOT NULL CHECK (method IN ('ocr', 'machine', 'human', 'edition')),
    reviewed    INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (document_id, kind)
);

-- charters whose text is taken from a newer edition (the CDC text is kept as 'original_cdc')
CREATE TABLE edition_text (
    document_id TEXT PRIMARY KEY REFERENCES document,
    key         TEXT NOT NULL,          -- literature key of the edition
    where_en    TEXT NOT NULL,
    where_hr    TEXT NOT NULL
);

-- people (pilot: the 50 charters of the accuracy sample); one name is not assumed to be one person
CREATE TABLE person (
    person_id TEXT PRIMARY KEY,
    name      TEXT NOT NULL           -- Latin form, nominative
);
CREATE TABLE person_mention (
    document_id TEXT NOT NULL REFERENCES document,
    person_id   TEXT NOT NULL REFERENCES person,
    quote       TEXT NOT NULL,        -- the words of the text
    role        TEXT NOT NULL CHECK (role IN ('issuer','party','witness','notary','official','dating','mentioned')),
    office      TEXT,
    kinship     TEXT,
    certainty   TEXT NOT NULL CHECK (certainty IN ('unreviewed','doubtful','confirmed'))
);

CREATE VIRTUAL TABLE text_search USING fts5 (
    document_id UNINDEXED, kind UNINDEXED, body,
    tokenize = "unicode61 remove_diacritics 2"
);

-- Doubtful or only machine-confirmed words (position = word index in the field),
-- and doubts about a whole document (field = 'document').
CREATE TABLE text_flag (
    document_id TEXT NOT NULL REFERENCES document,
    field       TEXT NOT NULL,
    position    INTEGER,
    pdf_page    INTEGER,
    word        TEXT,
    raw_word    TEXT,
    reading_general TEXT,
    reading_latin   TEXT,
    reason      TEXT NOT NULL,
    level       TEXT NOT NULL CHECK (level IN ('high', 'low')),
    status      TEXT NOT NULL CHECK (status IN ('open', 'confirmed', 'fixed', 'unreadable')),
    note        TEXT
);
CREATE INDEX text_flag_document ON text_flag (document_id, field, position);

CREATE VIEW v_document_quality AS
SELECT d.document_id,
       COALESCE(SUM(f.status = 'open' AND f.level = 'high'), 0) AS open_high,
       COALESCE(SUM(f.status = 'open' AND f.level = 'low'), 0)  AS open_low
FROM document d LEFT JOIN text_flag f USING (document_id)
GROUP BY d.document_id;

-- Rule-based guesses until a person confirms them (pipeline/classify.py).
CREATE TABLE classification (
    document_id TEXT NOT NULL REFERENCES document,
    kind        TEXT NOT NULL,   -- issuer | action | tradition | archive | edition
    value       TEXT NOT NULL,
    method      TEXT NOT NULL CHECK (method IN ('rule', 'machine', 'human')),
    status      TEXT NOT NULL CHECK (status IN ('open', 'confirmed'))
);

-- Engel2021: may be used with a reference; the original CSV files are never committed.
CREATE TABLE engel_settlement (
    engel_id    INTEGER PRIMARY KEY,
    kod         TEXT,
    medieval_name TEXT,
    modern_name TEXT,
    county      TEXT,
    kind        TEXT,
    parish      TEXT,
    owner_1498  TEXT,
    lat         REAL,
    lon         REAL,
    precision   TEXT             -- name | near, NULL if unlocated
);

-- Places named in the charters (data/manual/place_mentions.csv, pipeline/mentions.py). as_printed quotes
-- the charter text (source 'text') or, where the text does not show the name, the editor's summary.
CREATE TABLE place_mention (
    document_id TEXT NOT NULL REFERENCES document,
    as_printed  TEXT NOT NULL,
    role        TEXT NOT NULL CHECK (role IN ('property', 'origin')),
    place_id    TEXT REFERENCES place,     -- NULL: not identified
    certainty   TEXT NOT NULL CHECK (certainty IN ('unreviewed', 'doubtful', 'confirmed')),
    note        TEXT,
    source      TEXT NOT NULL CHECK (source IN ('text', 'regest', 'footnotes'))  -- footnotes: the editor's notes
);

-- Secondary literature, and what each charter page took from it.
CREATE TABLE literature (
    key         TEXT PRIMARY KEY,
    citation    TEXT NOT NULL,
    url         TEXT
);
CREATE TABLE charter_literature (
    document_id TEXT NOT NULL REFERENCES document,
    key         TEXT NOT NULL REFERENCES literature,
    pages       TEXT,
    used_en     TEXT NOT NULL,
    used_hr     TEXT NOT NULL
);

-- Located boundary marks, kept for later processing. The website does not show them.
CREATE TABLE walk_point (
    document_id TEXT NOT NULL REFERENCES document,
    steps       TEXT,                      -- walk steps it stands for; NULL: orientation
    name_en     TEXT NOT NULL,
    name_hr     TEXT NOT NULL,
    lat         REAL NOT NULL,
    lon         REAL NOT NULL,
    certainty   TEXT NOT NULL CHECK (certainty IN ('identified', 'probable', 'doubtful', 'context')),
    note_en     TEXT NOT NULL,
    note_hr     TEXT NOT NULL
);

-- Perambulations. heading and length only steer the schematic drawing.
CREATE TABLE boundary_step (
    document_id TEXT NOT NULL REFERENCES document,
    step        INTEGER NOT NULL,
    latin       TEXT NOT NULL,
    landmark_latin TEXT NOT NULL,
    landmark_en TEXT NOT NULL,             -- machine, unreviewed
    heading     TEXT,
    stated      TEXT,                      -- yes: the text gives this direction
    length      REAL,
    note        TEXT,
    landmark_hr TEXT NOT NULL,             -- machine, unreviewed
    note_hr     TEXT,
    PRIMARY KEY (document_id, step)
);

-- dates checked against the charter or outside sources (data/manual/date_checks.csv)
CREATE TABLE charter_link (             -- data/manual/charter_links.csv
    document_id TEXT NOT NULL REFERENCES document,
    kind        TEXT NOT NULL CHECK (kind IN ('confirms','copies','quotes','answers','cites','same')),
    target_id   TEXT REFERENCES document,  -- NULL: not printed in the volumes processed
    cited       TEXT,                      -- date of an outside charter, as far as known
    by_en       TEXT,
    by_hr       TEXT,
    certainty   TEXT NOT NULL CHECK (certainty IN ('certain','doubtful')),
    note_en     TEXT,
    note_hr     TEXT
);
CREATE TABLE price (                    -- data/manual/prices.csv; currencies are not converted
    document_id TEXT NOT NULL REFERENCES document,
    kind        TEXT NOT NULL CHECK (kind IN ('sale','auction','pledge')),
    object      TEXT NOT NULL,
    amount      REAL NOT NULL,
    unit        TEXT NOT NULL,
    gonjaj      REAL,                      -- area, where stated
    certainty   TEXT NOT NULL CHECK (certainty IN ('unreviewed','doubtful','confirmed')),
    quote       TEXT NOT NULL,             -- the Latin words that state the sum
    note_en     TEXT,
    note_hr     TEXT
);
CREATE TABLE date_check (
    document_id TEXT PRIMARY KEY REFERENCES document,
    status      TEXT NOT NULL CHECK (status IN ('corrected','doubtful','confirmed')),
    note_en     TEXT NOT NULL,
    note_hr     TEXT
);

-- links to images on Hungaricana; links only, the images may not be republished
CREATE TABLE charter_image (
    document_id TEXT NOT NULL REFERENCES document,
    dl_number   TEXT NOT NULL,           -- the archive's number
    url         TEXT NOT NULL,
    record_date TEXT,
    form        TEXT,                    -- Eredeti = original, Átírás = transcript
    match       TEXT NOT NULL CHECK (match IN ('charter','source','probable','checked')),
    note        TEXT,
    PRIMARY KEY (document_id, url)
);
