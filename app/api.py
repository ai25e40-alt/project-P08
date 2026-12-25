from typing import Optional

from fastapi import FastAPI

from app.tools import calc_slope, get_segment_data

api = FastAPI(title="P08 tools")


@api.get("/slope")
def slope(rise_cm: Optional[float] = None, run_cm: Optional[float] = None):
    return calc_slope(rise_cm, run_cm)


@api.get("/segment")
def segment(segment_id: Optional[int] = None):
    return get_segment_data(segment_id)
