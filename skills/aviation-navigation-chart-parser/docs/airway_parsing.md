# Airway Parsing

This guide covers extraction of enroute airways, ATS routes, RNAV routes, jet routes, victor airways, and direct route segments from enroute charts or AIP tables.

## Airway Metadata

Capture:

- `airway_id`: for example `V12`, `J42`, `UL620`, `Q102`, `T213`.
- `airway_type`: `victor`, `jet`, `low_altitude_rnav`, `high_altitude_rnav`, `ats_route`, `direct`, or `unknown`.
- `directionality`: `bidirectional`, `one_way`, `conditional`, or `unknown`.
- `source_chart`
- `source_date`
- `airspace_class` if printed.
- `fir_uir` if printed.

## Segment Extraction

Each segment connects two fixes or navaids:

```yaml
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
  direction: "bidirectional"
  reporting: "compulsory"
  confidence: "high"
```

## Courses

Charted courses may be printed as:

- Outbound and inbound magnetic courses.
- Radials from VORs.
- Tracks between RNAV fixes.
- True courses in polar regions or special chart conventions.

Set `course_reference` to:

- `magnetic`
- `true`
- `grid`
- `unknown`

Do not convert magnetic to true unless chart variation and conversion requirement are explicit.

## Distances

Use nautical miles for `distance_nm`.

Sources:

- Segment labels on route lines.
- AIP route tables.
- DME values printed next to fixes.

Do not compute missing distances from coordinates unless the user explicitly requests derived GIS values. If derived, mark the value as derived and confidence `medium` or `low`.

## Altitudes

Capture route altitude fields when present:

- `mea_ft`: minimum enroute altitude.
- `moca_ft`: minimum obstruction clearance altitude.
- `mra_ft`: minimum reception altitude.
- `maa_ft`: maximum authorized altitude.
- `minimum_crossing_altitude_ft`
- `changeover_point_nm`

If multiple altitude values appear on a segment, preserve each one separately.

## Reporting Points

Classify fixes as:

- `compulsory`
- `non_compulsory`
- `on_request`
- `unknown`

Use the chart legend as source evidence. Do not infer reporting status from symbol appearance unless the symbol is clear and the legend is known.

## Direction Restrictions

Some routes are one-way, conditional, or altitude-dependent. Capture textual notes:

```yaml
direction_restrictions:
  raw: "EASTBOUND ONLY FL195 AND ABOVE"
  parsed:
    direction: "eastbound"
    altitude_condition: "FL195 and above"
  confidence: "medium"
```

## Airway Validation

Check:

- Segment sequence is continuous unless gaps are explicitly charted.
- Fix identifiers are consistent across segments.
- Distances are positive.
- Courses are `0` through `360`.
- MEA/MOCA/MRA/MAA are non-negative.
- Direction restrictions are not silently dropped.

