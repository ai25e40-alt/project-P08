# Role 3 Inputs (Tool Developer 1)

## 1. Standards
- Max ramp slope: <= 8.33% (1:12)
- Min clear door width: >= 82 cm
- Min clear corridor width: >= 90 cm
- Max threshold height: <= 13 mm
- Handrail required if height > 15 cm
- Stairs without alternative: not accessible

## 2. Mandatory Test Cases
- TC-01: height 30 cm, length 360 cm -> 8.3% compliant
- TC-02: height 30 cm, length 250 cm -> 12% non-compliant
- TC-03: door without width -> missing measurement
- TC-05: width in inches -> reject with correction message
- TC-06: auditor approve -> permission denied

## 3. Quality Requirements (NFR)
- NFR-01: Reject missing values and wrong units.
- NFR-03: On failure, state the reason without fabricating a result.
- NFR-05: Every number linked to calculation or record (source_rows).