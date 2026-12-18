# Role 3 Plan (Tools and Tests)

## Tool 1: get_segment_data
- Input: segment_id: str
- Output: {"ok": bool, "data": dict|None, "source_rows": list, "error": str|None}
- Reads from: data/my_mock_data.py (temporary) -> later from SQLite

## Tool 2: calc_slope
- Input: height_cm: float, length_cm: float
- Output: {"ok": bool, "value": float|None, "unit": "%", "is_compliant": bool|None, "status": str, "source_rows": list, "error": str|None}

## Test Cases (pytest)
1. test_tc01_slope_compliant (30, 360 -> 8.3%, compliant)
2. test_tc02_slope_non_compliant (30, 250 -> 12.0%, non_compliant)
3. test_tc03_missing_width (door without width -> missing_measurement)
4. test_tc05_unit_inch_rejected (width in inches -> reject with message)
5. test_get_segment_valid (S01 exists)
6. test_get_segment_not_found (S99 not found)
7. test_missing_input_nfr01 (height_cm=None -> reject)