PRAGMA foreign_keys = ON;

CREATE TABLE operator (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE machine (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE
);

CREATE TABLE program (
    id                        INTEGER PRIMARY KEY AUTOINCREMENT,
    code                      TEXT NOT NULL UNIQUE,
    operator_id               INTEGER NOT NULL,
    machine_id                INTEGER NOT NULL,
    equivalent_hours          REAL NOT NULL CHECK (equivalent_hours >= 0),
    date_program              TEXT NOT NULL,
    FOREIGN KEY (operator_id) REFERENCES operator(id),
    FOREIGN KEY (machine_id)  REFERENCES machine(id)
);

CREATE TABLE tag (
    id                       INTEGER PRIMARY KEY AUTOINCREMENT,
    code                     TEXT NOT NULL UNIQUE,
    program_id               INTEGER NOT NULL,
    status                   TEXT NOT NULL DEFAULT "active"
                             CHECK (status IN ("active", "canceled")),
    FOREIGN KEY (program_id) REFERENCES program(id)
);

CREATE TABLE scanner_reading (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    tag_id  INTEGER NOT NULL UNIQUE,
    read_at TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (tag_id) REFERENCES tag(id)
);