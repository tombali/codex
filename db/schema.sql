-- Rebuilt from data/ by pipeline/02_build_db.py. Never edit the database by hand.
PRAGMA foreign_keys = ON;

CREATE TABLE volume (
    volume_id   TEXT PRIMARY KEY,          -- cdc-08
    title       TEXT NOT NULL,
    year_from   INTEGER,
    year_to     INTEGER,
    rights      TEXT NOT NULL,             -- as marked by the holding library
    source_url  TEXT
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
    kind        TEXT NOT NULL CHECK (kind IN ('original', 'regest_hr', 'translation_en', 'translation_hr')),
    body        TEXT NOT NULL,
    method      TEXT NOT NULL CHECK (method IN ('ocr', 'machine', 'human')),
    reviewed    INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (document_id, kind)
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
    method      TEXT NOT NULL CHECK (method IN ('rule', 'human')),
    status      TEXT NOT NULL CHECK (status IN ('open', 'confirmed'))
);

-- LOCAL ONLY: Engel2021, not for publication without BTK permission.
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

-- Places named in the editor's summaries, listed by hand (data/manual/place_mentions.csv).
CREATE TABLE place_mention (
    document_id TEXT NOT NULL REFERENCES document,
    as_printed  TEXT NOT NULL,
    role        TEXT NOT NULL CHECK (role IN ('property', 'origin')),
    place_id    TEXT REFERENCES place,     -- NULL: not identified
    certainty   TEXT NOT NULL CHECK (certainty IN ('unreviewed', 'doubtful', 'confirmed')),
    note        TEXT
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
