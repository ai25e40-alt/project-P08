# tests/test_tools.py
# Role 3 - Tests for get_segment_data and calc_slope

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.tools import get_segment_data, calc_slope


def test_tc01_slope_compliant():
    result = calc_slope(30, 360)
    assert result["ok"] is True
    assert result["value"] == 8.3
    assert result["is_compliant"] is True


def test_tc02_slope_non_compliant():
    result = calc_slope(30, 250)
    assert result["ok"] is True
    assert result["value"] == 12.0
    assert result["is_compliant"] is False


def test_missing_input_nfr01():
    result = calc_slope(None, 360)
    assert result["ok"] is False
    assert result["error"] == "missing_input"


def test_zero_length():
    result = calc_slope(30, 0)
    assert result["ok"] is False