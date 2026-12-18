# app/tools.py
# Role 3 - Tool Developer 1
# Tools: get_segment_data, calc_slope

from app import rules


def get_segment_data(segment_id: str) -> dict:
    """
    Retrieve segment measurements by ID.
    Input: segment_id (str)
    Output: {"ok": bool, "data": dict|None, "source_rows": list, "error": str|None}
    """
    # TODO: implement (later, with SQLite)
    pass


def calc_slope(height_cm: float, length_cm: float) -> dict:
    """
    Calculate ramp slope and compare to standard (<= 8.33%).
    Input: height_cm, length_cm (float)
    Output: {"ok": bool, "value": float|None, "unit": "%", "is_compliant": bool|None, "status": str, "source_rows": list, "error": str|None}
    """
    if height_cm is None or length_cm is None:
        return {
            "ok": False,
            "value": None,
            "unit": "%",
            "is_compliant": None,
            "status": rules.STATUS_MISSING,
            "source_rows": [],
            "error": rules.ERR_MISSING_INPUT
        }

    if length_cm <= 0:
        return {
            "ok": False,
            "value": None,
            "unit": "%",
            "is_compliant": None,
            "status": rules.STATUS_MISSING,
            "source_rows": [],
            "error": rules.ERR_MISSING_INPUT
        }

    slope_percent = (height_cm / length_cm) * 100
    is_compliant = (height_cm / length_cm) <= (1 / 12)

    return {
        "ok": True,
        "value": round(slope_percent, 1),
        "unit": "%",
        "is_compliant": is_compliant,
        "status": rules.STATUS_COMPLIANT if is_compliant else rules.STATUS_NON_COMPLIANT,
        "source_rows": [],
        "error": None
    }