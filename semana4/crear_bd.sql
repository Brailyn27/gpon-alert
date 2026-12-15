-- GPON Alert | SQLite | Semana 4 | datos ficticios
PRAGMA foreign_keys = ON;
BEGIN;

CREATE TABLE olt (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE
);
CREATE TABLE puerto_pon (
    id INTEGER PRIMARY KEY,
    olt_id INTEGER NOT NULL REFERENCES olt(id),
    codigo TEXT NOT NULL,
    UNIQUE (olt_id, codigo)
);
CREATE TABLE onu (
    id INTEGER PRIMARY KEY,
    puerto_id INTEGER NOT NULL REFERENCES puerto_pon(id),
    numero INTEGER NOT NULL CHECK (numero > 0),
    UNIQUE (puerto_id, numero)
);
CREATE TABLE sondeo (
    id INTEGER PRIMARY KEY,
    puerto_id INTEGER NOT NULL REFERENCES puerto_pon(id),
    fecha TEXT NOT NULL,
    resultado TEXT NOT NULL CHECK (resultado IN ('VALIDO', 'FALLIDO')),
    UNIQUE (puerto_id, fecha)
);
CREATE TABLE lectura_onu (
    id INTEGER PRIMARY KEY,
    sondeo_id INTEGER NOT NULL REFERENCES sondeo(id),
    onu_id INTEGER NOT NULL REFERENCES onu(id),
    estado TEXT NOT NULL CHECK (estado IN ('EN_LINEA', 'CAIDA')),
    UNIQUE (sondeo_id, onu_id)
);
CREATE TABLE incidencia (
    id INTEGER PRIMARY KEY,
    puerto_id INTEGER NOT NULL REFERENCES puerto_pon(id),
    apertura TEXT NOT NULL,
    cierre TEXT CHECK (cierre IS NULL OR cierre >= apertura),
    UNIQUE (puerto_id, apertura)
);
CREATE UNIQUE INDEX incidencia_activa_por_puerto
    ON incidencia (puerto_id) WHERE cierre IS NULL;
CREATE TABLE incidencia_onu (
    id INTEGER PRIMARY KEY,
    incidencia_id INTEGER NOT NULL REFERENCES incidencia(id),
    onu_id INTEGER NOT NULL REFERENCES onu(id),
    UNIQUE (incidencia_id, onu_id)
);

-- Ejemplo de una alerta activa y dos eventos resueltos.
INSERT INTO olt VALUES
    (1, 'OLT Piloto ZTE'), (2, 'OLT Laboratorio A'), (3, 'OLT Laboratorio B');
INSERT INTO puerto_pon VALUES
    (1, 1, '1/1/1'), (2, 1, '1/1/2'), (3, 1, '1/1/3');
INSERT INTO onu VALUES
    (1, 1, 1), (2, 1, 2), (3, 1, 3),
    (4, 2, 1), (5, 2, 2), (6, 2, 3),
    (7, 3, 1), (8, 3, 2), (9, 3, 3);
INSERT INTO sondeo VALUES
    (1, 1, '2026-12-15 14:05:00', 'VALIDO'),
    (2, 1, '2026-12-15 14:10:00', 'VALIDO'),
    (3, 1, '2026-12-15 14:15:00', 'FALLIDO'),
    (4, 2, '2026-12-15 13:20:00', 'VALIDO'),
    (5, 3, '2026-12-14 18:45:00', 'VALIDO');
INSERT INTO lectura_onu VALUES
    (1, 1, 1, 'CAIDA'), (2, 1, 2, 'CAIDA'), (3, 1, 3, 'CAIDA'),
    (4, 2, 1, 'CAIDA'), (5, 2, 2, 'CAIDA'), (6, 2, 3, 'CAIDA'),
    (7, 4, 4, 'EN_LINEA'), (8, 4, 5, 'EN_LINEA'), (9, 4, 6, 'EN_LINEA'),
    (10, 5, 7, 'EN_LINEA'), (11, 5, 8, 'EN_LINEA'), (12, 5, 9, 'EN_LINEA');
INSERT INTO incidencia VALUES
    (1, 1, '2026-12-15 14:10:00', NULL),
    (2, 2, '2026-12-15 12:40:00', '2026-12-15 13:20:00'),
    (3, 3, '2026-12-14 18:00:00', '2026-12-14 18:45:00');
INSERT INTO incidencia_onu VALUES
    (1, 1, 1), (2, 1, 2), (3, 1, 3),
    (4, 2, 4), (5, 2, 5), (6, 2, 6),
    (7, 3, 7), (8, 3, 8), (9, 3, 9);
COMMIT;
