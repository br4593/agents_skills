# Enroute Chart Example

This example shows a realistic airway extraction from a user-provided enroute chart or AIP route table. Values are sample research data, not navigation data.

## Human-Readable Summary

Parsed sample airway `V12` from `ALPHA` to `CHARL` via `BRAVO`. Segment courses, distances, MEA, MOCA, and reporting status were extracted. Coordinates are included where visible; unknown coordinates remain `null`.

## Machine-Readable Output

```yaml
warning: "NOT FOR REAL-WORLD NAVIGATION. Verify against current official aviation publications."
source:
  title: "Sample Low Enroute Chart"
  file_name: "sample_enroute_chart.pdf"
  source_date: "unknown"
  issuing_authority: "Example Authority"
  page: "L-1"
  extraction_notes:
    - "Sample data for parser documentation."
human_readable_summary:
  text: "Sample V12 airway extraction with two segments, courses, distances, altitude limits, and reporting points."
  unknowns:
    - "CHARL coordinate not visible in source crop."
airway:
  airway_id: "V12"
  airway_type: "victor"
  directionality: "bidirectional"
  fir_uir: "Example FIR"
  airspace_class: null
  confidence: "high"
segments:
  - sequence: 1
    from: "ALPHA"
    to: "BRAVO"
    course_outbound_deg: 087
    course_inbound_deg: 267
    course_reference: "magnetic"
    distance_nm: 34
    mea_ft: 5000
    moca_ft: 3200
    mra_ft: null
    maa_ft: null
    minimum_crossing_altitude_ft: null
    changeover_point_nm: 18
    direction: "bidirectional"
    reporting: "compulsory"
    direction_restrictions:
      raw: null
      parsed: null
      confidence: "low"
    validation:
      status: "passed"
      issues: []
    confidence: "high"
  - sequence: 2
    from: "BRAVO"
    to: "CHARL"
    course_outbound_deg: 093
    course_inbound_deg: 273
    course_reference: "magnetic"
    distance_nm: 41
    mea_ft: 7000
    moca_ft: 4500
    mra_ft: null
    maa_ft: 17000
    minimum_crossing_altitude_ft: null
    changeover_point_nm: null
    direction: "bidirectional"
    reporting: "non_compulsory"
    direction_restrictions:
      raw: "Not authorized below 7000 between BRAVO and CHARL"
      parsed:
        direction: "bidirectional"
        altitude_condition: "7000 ft and above"
      confidence: "medium"
    validation:
      status: "passed"
      issues: []
    confidence: "high"
waypoints:
  - identifier: "ALPHA"
    type: "VOR_DME"
    coordinates:
      raw: "315900N 0343000E"
      latitude_deg: 31.983333
      longitude_deg: 34.5
      format: "compact_dms"
      confidence: "high"
    navaid:
      type: "VOR_DME"
      frequency:
        value: 114.20
        unit: "MHz"
      channel: null
    confidence: "high"
  - identifier: "BRAVO"
    type: "intersection"
    coordinates:
      raw: "320500N 0350400E"
      latitude_deg: 32.083333
      longitude_deg: 35.066667
      format: "compact_dms"
      confidence: "high"
    navaid:
      type: null
      frequency:
        value: null
        unit: null
      channel: null
    confidence: "high"
  - identifier: "CHARL"
    type: "intersection"
    coordinates:
      raw: null
      latitude_deg: null
      longitude_deg: null
      format: "unknown"
      confidence: "low"
    navaid:
      type: null
      frequency:
        value: null
        unit: null
      channel: null
    confidence: "medium"
validation:
  status: "passed_with_warnings"
  issues:
    - "CHARL coordinate not visible; left null."
    - "Sample data only; not sourced from an official current chart."
```

