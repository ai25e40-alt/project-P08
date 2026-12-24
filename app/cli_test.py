# app/cli_test.py
# CLI test for Role 3 tools (no AI, no UI)

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.tools import calc_slope, get_segment_data

print("=== calc_slope ===")
print("TC-01 (30, 380):", calc_slope(30, 380))
print("TC-02 (30, 250):", calc_slope(30, 250))
print("Missing input:", calc_slope(None, 380))
print("Zero length:", calc_slope(30, 0))

print("\n=== get_segment_data ===")
print("S01 (exists):", get_segment_data(1))
print("S999 (not found):", get_segment_data(999))