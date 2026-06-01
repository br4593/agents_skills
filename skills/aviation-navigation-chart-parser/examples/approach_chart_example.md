# Approach Chart Example

This example shows a realistic extraction format from a user-provided approach plate. Values are sample research data, not navigation data.

## Human-Readable Summary

Parsed sample `ILS OR LOC RWY 27` approach for `ZZZZ Example International`. The final approach course is `274` degrees magnetic. The procedure includes IAF `DEXEN`, IF `LAMBO`, FAF `FALIX`, MAPt at `RW27`, and a missed approach climb to `3000 ft` direct `HOLDX` with right turns. Unknown fields are left as `null`.

## Machine-Readable Output

```yaml
warning: "NOT FOR REAL-WORLD NAVIGATION. Verify against current official aviation publications."
source:
  title: "ILS OR LOC RWY 27"
  file_name: "sample_approach_plate.pdf"
  source_date: "unknown"
  issuing_authority: "Example Authority"
  page: "APP-27"
  extraction_notes:
    - "Sample data for parser documentation."
human_readable_summary:
  text: "Sample ILS/LOC RWY 27 extraction with ordered fixes, constraints, navaid frequency, and missed approach."
  unknowns:
    - "Airport elevation not visible in sample crop."
procedure:
  name: "ILS OR LOC RWY 27"
  type: "APPROACH"
  airport_identifier: "ZZZZ"
  airport_name: "Example International"
  runway: "27"
  navigation_spec: "ILS"
  approach_type: "ILS_OR_LOC"
  final_approach_course_deg: 274
  course_reference: "magnetic"
  charted_requirements:
    - "DME required"
  confidence: "high"
navaids:
  - identifier: "IZZZ"
    name: "Example Localizer"
    type: "LOC"
    frequency:
      value: 110.30
      unit: "MHz"
    channel: null
    coordinates:
      raw: null
      latitude_deg: null
      longitude_deg: null
      format: "unknown"
      confidence: "low"
    validation:
      status: "passed"
      issues: []
    confidence: "high"
fixes:
  - identifier: "DEXEN"
    role: "IAF"
    coordinates:
      raw: "320512N 0344018E"
      latitude_deg: 32.086667
      longitude_deg: 34.671667
      format: "compact_dms"
      confidence: "high"
    altitude_constraint:
      raw: "4000"
      type: "at_or_above"
      altitude_ft: 4000
      altitude_upper_ft: null
      confidence: "medium"
    speed_constraint:
      raw: null
      type: null
      speed_kt: null
      applies_to: null
      confidence: "low"
    confidence: "high"
  - identifier: "LAMBO"
    role: "IF"
    coordinates:
      raw: "320233N 0344612E"
      latitude_deg: 32.0425
      longitude_deg: 34.77
      format: "compact_dms"
      confidence: "high"
    altitude_constraint:
      raw: "3000"
      type: "at_or_above"
      altitude_ft: 3000
      altitude_upper_ft: null
      confidence: "high"
    speed_constraint:
      raw: "MAX 210 KT"
      type: "maximum"
      speed_kt: 210
      applies_to: "until FAF"
      confidence: "high"
    confidence: "high"
  - identifier: "FALIX"
    role: "FAF"
    coordinates:
      raw: "320012N 0345212E"
      latitude_deg: 32.003333
      longitude_deg: 34.87
      format: "compact_dms"
      confidence: "high"
    altitude_constraint:
      raw: "2000"
      type: "at"
      altitude_ft: 2000
      altitude_upper_ft: null
      confidence: "high"
    speed_constraint:
      raw: null
      type: null
      speed_kt: null
      applies_to: null
      confidence: "low"
    confidence: "high"
legs:
  - sequence: 1
    leg_type: "track_to_fix"
    from: "DEXEN"
    to: "LAMBO"
    instruction: "Track 094 to LAMBO"
    course_deg: 094
    course_reference: "magnetic"
    heading_deg: null
    distance_nm: 6.5
    altitude_constraint:
      raw: "at or above 3000 at LAMBO"
      type: "at_or_above"
      altitude_ft: 3000
      altitude_upper_ft: null
      confidence: "high"
    speed_constraint:
      raw: null
      type: null
      speed_kt: null
      applies_to: null
      confidence: "low"
    notes: []
    validation:
      status: "passed"
      issues: []
    confidence: "high"
  - sequence: 2
    leg_type: "track_to_fix"
    from: "LAMBO"
    to: "FALIX"
    instruction: "Intercept final approach course 274 inbound"
    course_deg: 274
    course_reference: "magnetic"
    heading_deg: null
    distance_nm: 5.2
    altitude_constraint:
      raw: "cross FALIX at 2000"
      type: "at"
      altitude_ft: 2000
      altitude_upper_ft: null
      confidence: "high"
    speed_constraint:
      raw: "MAX 210 KT until FALIX"
      type: "maximum"
      speed_kt: 210
      applies_to: "until FALIX"
      confidence: "high"
    notes: []
    validation:
      status: "passed"
      issues: []
    confidence: "high"
holding_patterns:
  - fix: "HOLDX"
    inbound_course_deg: 090
    course_reference: "magnetic"
    turn_direction: "right"
    leg_time_min: 1
    leg_distance_nm: null
    minimum_altitude_ft: 3000
    maximum_altitude_ft: null
    maximum_speed_kt: null
    phase: "missed_approach"
    notes: []
    confidence: "medium"
missed_approach:
  raw_text: "Climb to 3000 direct HOLDX and hold."
  initial_climb_altitude_ft: 3000
  route:
    - sequence: 1
      instruction: "climb direct HOLDX"
      fix: "HOLDX"
      altitude_constraint:
        type: "at"
        altitude_ft: 3000
  holding_pattern:
    fix: "HOLDX"
    inbound_course_deg: 090
    turn_direction: "right"
    leg_time_min: 1
  communications: []
  confidence: "medium"
frequencies:
  - type: "ILS_LOCALIZER"
    name: "IZZZ"
    value_mhz: 110.30
    value_khz: null
    notes: null
    validation:
      status: "passed"
      issues: []
    confidence: "high"
validation:
  status: "passed_with_warnings"
  issues:
    - "Sample data only; not sourced from an official current chart."
```

