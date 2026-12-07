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
    name        TEXT NOT NULL,
    lat         REAL,
    lon         REAL,
    certainty   TEXT NOT NULL,             -- reviewed | unreviewed | unlocated
    coord_source TEXT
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

