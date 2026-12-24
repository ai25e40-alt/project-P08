# app/tool_schemas.py
# Tool schemas for LLM integration (for Role 5 - Agent Integration)

TOOL_SCHEMAS = [
    {
        "name": "calc_slope",
        "description": "Calculate ramp slope percentage from rise and run, and compare to standard (<= 8.3%)",
        "parameters": {
            "type": "object",
            "properties": {
                "rise_cm": {"type": "number", "description": "Height difference in cm (rise)"},
                "run_cm": {"type": "number", "description": "Horizontal length in cm (run)"}
            },
            "required": ["rise_cm", "run_cm"]
        }
    },
    {
        "name": "get_segment_data",
        "description": "Retrieve segment measurements from the database by segment ID",
        "parameters": {
            "type": "object",
            "properties": {
                "segment_id": {"type": "integer", "description": "Segment ID (e.g. 1 for S01)"}
            },
            "required": ["segment_id"]
        }
    }
]