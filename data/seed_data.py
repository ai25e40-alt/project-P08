# data/seed_data.py
# P08 Accessibility Project - Seed Data (from Role 2)
# Run: python data/seed_data.py

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'project.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')


def create_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Load schema
    with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
        cursor.executescript(f.read())

    # Clear existing data (for re-runs)
    cursor.execute("DELETE FROM Measurements")
    cursor.execute("DELETE FROM Fixes")
    cursor.execute("DELETE FROM Segments")
    cursor.execute("DELETE FROM Points")
    cursor.execute("DELETE FROM Standards")

    # Points (from official seed data)
    points = [
        (1, "Main Building A Gate"),
        (2, "Main Building A Entrance"),
        (3, "First Floor Corridor"),
        (4, "Room 5"),
        (5, "Main Building A Elevator"),
        (6, "Street Sidewalk"),
    ]
    cursor.executemany("INSERT INTO Points VALUES (?, ?)", points)

    # Segments
    segments = [
        (1, 1, 2, "ramp", 3.8),
        (2, 2, 3, "ramp", 2.5),
        (3, 3, 4, "door", 0.9),
        (4, 3, 5, "corridor", 12.0),
        (5, 1, 6, "corridor", 8.0),
        (6, 6, 2, "sidewalk", 15.0),
        (7, 2, 4, "stairs", 1.2),
        (8, 5, 3, "elevator", 0.5),
    ]
    cursor.executemany("INSERT INTO Segments VALUES (?, ?, ?, ?, ?)", segments)

    # Measurements (from official seed data)
    measurements = [
        # segment_id, rise_cm, run_cm, clear_width_cm, threshold_mm, handrail, surface, measured_by, measured_at, data_source
        (1, 30, 380, None, None, "yes", "fixed", "1", "2026-03-01", "synthetic"),
        (2, 30, 250, None, None, "yes", "fixed", "1", "2026-03-01", "synthetic"),
        (3, None, None, None, None, "no", "fixed", "2", "2026-03-02", "synthetic"),  # door without width
        (4, None, None, 95, None, "no", "fixed", "2", "2026-03-02", "synthetic"),
        (5, None, None, 80, None, "no", "gravel", "2", "2026-03-02", "synthetic"),
        (6, None, None, 120, None, "no", "fixed", "1", "2026-03-03", "synthetic"),
        (7, 45, 120, 110, None, "no", "fixed", "1", "2026-03-03", "synthetic"),
        (8, None, None, 100, None, "no", "fixed", "1", "2026-03-03", "synthetic"),
    ]
    cursor.executemany(
        "INSERT INTO Measurements VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        measurements
    )

    # Standards
    standards = [
        ("R1", "ramp", "max_slope", 8.3, "%", "TBD with Engineering Dept."),
        ("R2", "ramp", "handrail_required_if_height_gt", 15, "cm", "TBD with Engineering Dept."),
        ("R3", "door", "min_clear_width", 82, "cm", "TBD with Engineering Dept."),
        ("R4", "corridor", "min_clear_width", 90, "cm", "TBD with Engineering Dept."),
        ("R5", "threshold", "max_height", 13, "mm", "TBD with Engineering Dept."),
        ("R6", "stairs", "needs_alternative", 1, "-", "TBD with Engineering Dept."),
    ]
    cursor.executemany("INSERT INTO Standards VALUES (?, ?, ?, ?, ?, ?)", standards)

    # Fixes
    fixes = [
        (1, 2, "steep_slope (12%)", "medium", 1, "draft"),
        (2, 5, "narrow_corridor (80 cm)", "high", 1, "draft"),
        (3, 3, "door_without_width", "low", 1, "draft"),
        (4, 7, "stairs_without_alternative", "high", 2, "draft"),
    ]
    cursor.executemany("INSERT INTO Fixes VALUES (?, ?, ?, ?, ?, ?)", fixes)

    conn.commit()
    conn.close()
    print("Database created and seeded successfully.")


if __name__ == "__main__":
    create_db()