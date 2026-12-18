# tests/test_tools.py
# Role 3 - Tests for get_segment_data and calc_slope

import sys
import os

# Add project root to path so we can import app.tools
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.tools import get_segment_data, calc_slope


def test_tc01_slope_compliant():
    """TC-01: height 30, length 360 -> 8.3% compliant"""
    pass  # TODO: implement


def test_tc02_slope_non_compliant():
    """TC-02: height 30, length 250 -> 12.0% non_compliant"""
    pass  # TODO: implement


def test_tc03_missing_width():
    """TC-03: door without width -> missing_measurement"""
    pass  # TODO: implement


def test_tc05_unit_inch_rejected():
    """TC-05: width in inches -> reject with message"""
    pass  # TODO: implement


def test_get_segment_valid():
    """get_segment_data('S01') -> ok=True"""
    pass  # TODO: implement


def test_get_segment_not_found():
    """get_segment_data('S99') -> ok=False"""
    pass  # TODO: implement


def test_missing_input_nfr01():
    """NFR-01: height_cm=None -> reject"""
    pass  # TODO: implement