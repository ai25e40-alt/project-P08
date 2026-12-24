# Tools Usage Guide (for Role 4 - UI)

This guide shows how to call the Role 3 tools from the UI.

## calc_slope

```python
from app.tools import calc_slope

result = calc_slope(rise_cm=30, run_cm=380)
# result = {
#   "ok": True,
#   "value": 7.9,
#   "unit": "%",
#   "is_compliant": True,
#   "status": "compliant",
#   "source_rows": [],
#   "error": None
# }