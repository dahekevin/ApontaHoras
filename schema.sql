PRAGMA foreign_keys = ON;

CREATE TABLE operario (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    nome    TEXT NOT NULL
);

CREATE TABLE maquina (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo  TEXT NOT NULL UNIQUE
);

CREATE TABLE programacao (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo              TEXT NOT NULL UNIQUE,
    operario_id         INTEGER NOT NULL,
    maquina_id          INTEGER NOT NULL,
    horas_equivalentes  REAL NOT NULL CHECK (horas_equivalentes > 0),
    data_programada     TEXT NOT NULL,
    FOREIGN KEY (operario_id) REFERENCES operario(id),
    FOREIGN KEY (maquina_id)  REFERENCES maquina(id)
);

CREATE TABLE etiqueta (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo          TEXT NOT NULL UNIQUE,
    programacao_id  INTEGER NOT NULL,
    status          TEXT NOT NULL DEFAULT 'ativa'
                    CHECK (status IN ('ativa', 'cancelada')),
    FOREIGN KEY (programacao_id) REFERENCES programacao(id)
);

CREATE TABLE leitura_scanner (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    etiqueta_id  INTEGER NOT NULL UNIQUE,
    lido_em      TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (etiqueta_id) REFERENCES etiqueta(id)
);