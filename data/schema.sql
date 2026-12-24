-- data/schema.sql
-- P08 Accessibility Project - Database Schema
-- Based on Role 2 Data Dictionary (official)

CREATE TABLE IF NOT EXISTS Points (
    id_point INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Segments (
    segment_id INTEGER PRIMARY KEY,
    from_point INTEGER NOT NULL,
    to_point INTEGER NOT NULL,
    type TEXT NOT NULL,
    length_m REAL NOT NULL,
    FOREIGN KEY (from_point) REFERENCES Points(id_point),
    FOREIGN KEY (to_point) REFERENCES Points(id_point)
);

CREATE TABLE IF NOT EXISTS Measurements (
    segment_id INTEGER PRIMARY KEY,
    rise_cm REAL,
    run_cm REAL,
    clear_width_cm REAL,
    threshold_mm REAL,
    handrail TEXT,
    surface TEXT,
    measured_by TEXT,
    measured_at TEXT,
    data_source TEXT,
    FOREIGN KEY (segment_id) REFERENCES Segments(segment_id)
);

CREATE TABLE IF NOT EXISTS Standards (
    rule_id TEXT PRIMARY KEY,
    element TEXT NOT NULL,
    parameter TEXT NOT NULL,
    limit_value REAL NOT NULL,
    unit TEXT,
    source TEXT
);

CREATE TABLE IF NOT EXISTS Fixes (
    fix_id INTEGER PRIMARY KEY,
    segment_id INTEGER NOT NULL,
    issue TEXT NOT NULL,
    est_cost_level TEXT,
    routes_affected INTEGER,
    status TEXT,
    FOREIGN KEY (segment_id) REFERENCES Segments(segment_id)
);