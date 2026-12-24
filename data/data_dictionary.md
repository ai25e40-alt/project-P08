# Data Dictionary - P08 (Official from Role 2)

## Points
| Field | Meaning | Type | Unit | Required |
|---|---|---|---|---|
| id_point | Point ID (PK) | Integer | - | Yes |
| name | Point name (gate, entrance, corridor, room, elevator, sidewalk) | Text | - | Yes |

## Segments
| Field | Meaning | Type | Unit | Required |
|---|---|---|---|---|
| segment_id | Segment ID (PK) | Integer | - | Yes |
| from_point | Start point (FK Points.id_point) | Integer | - | Yes |
| to_point | End point (FK Points.id_point) | Integer | - | Yes |
| type | Segment type (ramp, door, corridor, sidewalk, stairs, elevator) | Text | - | Yes |
| length_m | Total length | Real | meter | Yes |

## Measurements
| Field | Meaning | Type | Unit | Required |
|---|---|---|---|---|
| segment_id | Segment ID (PK, FK Segments) | Integer | - | Yes |
| rise_cm | Height difference (ramp start to end) | Real | cm | Yes (ramp) |
| run_cm | Horizontal length of ramp | Real | cm | Yes (ramp) |
| clear_width_cm | Clear width (door or corridor) | Real | cm | Yes (door/corridor) |
| threshold_mm | Threshold height | Real | mm | No |
| handrail | Handrail present? (yes/no) | Text | - | Yes (ramp) |
| surface | Surface type (fixed, gravel, slippery) | Text | - | No |
| measured_by | Measurer name/ID | Text | - | Yes |
| measured_at | Measurement date | Text (YYYY-MM-DD) | - | Yes |
| data_source | Data source (synthetic/field) | Text | - | No |

## Standards
| Field | Meaning | Type | Unit | Required |
|---|---|---|---|---|
| rule_id | Rule ID (PK) | Text | - | Yes |
| element | Element (ramp, door, corridor, threshold, stairs) | Text | - | Yes |
| parameter | Parameter name | Text | - | Yes |
| limit_value | Limit value | Real | depends | Yes |
| unit | Unit (%, cm, mm) | Text | - | Yes |
| source | Source (to be confirmed with Engineering Dept.) | Text | - | Yes |

## Fixes
| Field | Meaning | Type | Unit | Required |
|---|---|---|---|---|
| fix_id | Fix ID (PK) | Integer | - | Yes |
| segment_id | Segment needing fix (FK Segments) | Integer | - | Yes |
| issue | Problem description | Text | - | Yes |
| est_cost_level | Estimated cost (low/medium/high) | Text | - | Yes |
| routes_affected | Number of routes opened by fix | Integer | - | No |
| status | Fix status (draft/approved/done) | Text | - | Yes |