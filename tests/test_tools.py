# tests/test_tools.py
# Role 3 - Tests for get_segment_data and calc_slope

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.tools import get_segment_data, calc_slope


def test_tc01_slope_compliant():
    # S01: rise=30, run=380 -> 7.9% (compliant)
    result = calc_slope(30, 380)
    assert result["ok"] is True
    assert result["is_compliant"] is True


def test_tc02_slope_non_compliant():
    # S02: rise=30, run=250 -> 12.0% (non-compliant)
    result = calc_slope(30, 250)
    assert result["ok"] is True
    assert result["is_compliant"] is False


def test_missing_input_nfr01():
    result = calc_slope(None, 380)
    assert result["ok"] is False
    assert result["error"] == "missing_input"


def test_zero_length():
    result = calc_slope(30, 0)
    assert result["ok"] is False


def test_get_segment_valid():
    # S01 exists in project.db
    result = get_segment_data(1)
    assert result["ok"] is True
    assert result["data"]["rise_cm"] == 30


def test_get_segment_not_found():
    # S999 does not exist
    result = get_segment_data(999)
    assert result["ok"] is False
    assert result["error"] == "not_found"