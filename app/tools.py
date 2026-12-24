# app/tools.py
# Role 3 - Tool Developer 1
# Tools: get_segment_data, calc_slope

import sqlite3
import os
from app import rules

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'project.db')


def get_segment_data(segment_id: int) -> dict:
    """
    Retrieve segment measurements from SQLite database by segment ID.

    Input:
        segment_id (int): Segment ID (e.g. 1 for S01)

    Output (dict):
        ok (bool): True if found, False otherwise
        data (dict|None): Measurement fields (rise_cm, run_cm, clear_width_cm,
                          threshold_mm, handrail, surface)
        source_rows (list): Segment IDs used (for NFR-05)
        error (str|None): Error code if failed (missing_input, not_found)
    """
    if segment_id is None:
        return {"ok": False, "data": None, "source_rows": [], "error": rules.ERR_MISSING_INPUT}

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT m.segment_id, m.rise_cm, m.run_cm, m.clear_width_cm,
               m.threshold_mm, m.handrail, m.surface
        FROM Measurements m
        WHERE m.segment_id = ?
    """, (segment_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return {"ok": False, "data": None, "source_rows": [], "error": rules.ERR_NOT_FOUND}

    return {
        "ok": True,
        "data": {
            "segment_id": row[0],
            "rise_cm": row[1],
            "run_cm": row[2],
            "clear_width_cm": row[3],
            "threshold_mm": row[4],
            "handrail": row[5],
            "surface": row[6],
        },
        "source_rows": [row[0]],
        "error": None
    }


def calc_slope(rise_cm: float, run_cm: float) -> dict:
    """
    Calculate ramp slope percentage and compare to the standard (<= 8.3%).

    Input:
        rise_cm (float): Height difference in cm (rise)
        run_cm (float): Horizontal length in cm (run)

    Output (dict):
        ok (bool): True if calculated, False if input invalid
        value (float|None): Slope percentage (rounded to 1 decimal)
        unit (str): "%"
        is_compliant (bool|None): True if <= 1:12 (8.33%), False otherwise
        status (str): compliant | non_compliant | missing_measurement
        source_rows (list): Source rows (empty for calculation)
        error (str|None): Error code if failed (missing_input)
    """
    if rise_cm is None or run_cm is None:
        return {
            "ok": False, "value": None, "unit": "%", "is_compliant": None,
            "status": rules.STATUS_MISSING, "source_rows": [],
            "error": rules.ERR_MISSING_INPUT
        }

    if run_cm <= 0:
        return {
            "ok": False, "value": None, "unit": "%", "is_compliant": None,
            "status": rules.STATUS_MISSING, "source_rows": [],
            "error": rules.ERR_MISSING_INPUT
        }

    slope_percent = (rise_cm / run_cm) * 100
    is_compliant = (rise_cm / run_cm) <= (1 / 12)

    return {
        "ok": True,
        "value": round(slope_percent, 1),
        "unit": "%",
        "is_compliant": is_compliant,
        "status": rules.STATUS_COMPLIANT if is_compliant else rules.STATUS_NON_COMPLIANT,
        "source_rows": [],
        "error": None
    }