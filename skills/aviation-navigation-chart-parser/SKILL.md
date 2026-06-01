---
name: aviation-navigation-chart-parser
description: Parse aviation charts, AIPs, airport diagrams, SID/STAR procedures, approach plates and enroute charts into structured navigation data.
---

# Aviation Navigation Chart Parser

Use this skill to extract structured navigation data from user-provided aviation charts, AIP text, airport diagrams, SID/STAR charts, approach plates, and enroute charts for flight simulator, GIS, and avionics research workflows.

This skill is for analysis of material the user provides or explicitly authorizes. Do not create code or workflows that automatically fetch copyrighted, paywalled, private, or access-controlled chart products. Do not use extracted outputs for real-world navigation.

Every final extracted navigation output must include this exact warning:

```text
NOT FOR REAL-WORLD NAVIGATION. Verify against current official aviation publications.
```

## Core Principles

- Extract only data visible in the supplied source or stated by the user.
- Do not invent missing chart data. Use `null` for machine-readable fields and `"unknown"` for human-readable summaries when the source does not provide a value.
- Preserve source units and normalize where useful. For example, keep altitude in feet when charted in feet, frequency in MHz or kHz as charted, and distance in nautical miles.
- Record source evidence for each important extracted value when possible, such as chart label, table row, note, or procedure segment.
- Assign a confidence value to each extracted item: `high`, `medium`, or `low`.
- Separate human-readable summaries from machine-readable output.
- Prefer structured YAML or JSON for downstream use in flight simulator scenery, GIS, avionics research, and database import workflows.

## Extraction Targets

Extract these data classes when present:

- Waypoint coordinates: fixes, intersections, named waypoints, runway thresholds, navaid positions, holding fixes, missed approach points.
- Navaid data: identifier, name, type, frequency, channel, coordinates, magnetic variation if present, DME availability, service volume if present.
- Airport/runway data: ICAO/IATA/local identifiers, airport name, ARP coordinates, elevation, runways, thresholds, dimensions, surface, lighting, declared distances if present.
- SID/STAR procedure data: procedure name, runway transitions, enroute transitions, ordered legs, fixes, courses, distances, altitude constraints, speed constraints, notes.
- Approach procedure data: approach type, runway, navaid/final approach course, feeder routes, IAF/IF/FAF/MAPt, stepdown fixes, minima references when present, missed approach instructions.
- Enroute airway data: airway identifier, segment sequence, fixes/navaids, courses, distances, MEA/MOCA/MRA/MAA where present, direction restrictions, reporting points.
- Frequencies: tower, ground, approach, departure, ATIS/AWOS/ASOS, CTAF, UNICOM, clearance delivery, FSS, VOR, ILS, LOC, NDB.
- Altitude constraints: at, at-or-above, at-or-below, between, mandatory crossing restrictions, procedure altitude notes.
- Speed constraints: maximum/minimum IAS restrictions, aircraft category conditions, procedural speed notes.
- Courses: magnetic/true course labels, bearings, radials, tracks, final approach course, inbound/outbound holding courses.
- Distances: DME distances, leg distances, runway lengths, holding leg lengths/times, distance-to-fix values.
- Holding patterns: fix, inbound course, turn direction, leg time/distance, altitude, speed, entry limitations if charted.
- Missed approach instructions: climb instructions, turn direction, navigation route, holding fix, altitude target, communication notes.

## Workflow

1. Identify chart type using `docs/chart_types.md`.
2. Extract source metadata: chart title, airport/procedure/airway name, effective date if visible, issuing authority if visible, page identifier, and source filename.
3. Parse coordinates using `docs/coordinate_formats.md`.
4. Extract domain-specific elements:
   - Airport diagrams: use `templates/airport_output.yaml`.
   - Approach plates: use `templates/procedure_output.yaml`.
   - SID/STAR procedures: use `templates/procedure_output.yaml`.
   - Enroute charts: use `templates/airway_output.yaml`.
   - Standalone fix/navaid lists: use `templates/waypoint_output.yaml`.
5. Validate fields using `docs/validation_rules.md`.
6. Mark uncertain or unreadable values as `null` or `"unknown"` and set confidence to `low`.
7. Produce both:
   - A concise human-readable extraction summary.
   - A machine-readable YAML block matching the relevant template.
8. End every final extracted navigation output with the required warning.

## Confidence Guidance

- `high`: value is clearly printed, unambiguous, and passes validation.
- `medium`: value is visible but requires interpretation, OCR correction, or context from nearby labels.
- `low`: value is partially obscured, ambiguous, inferred from a procedure sequence, or fails a non-critical validation check.

Do not upgrade confidence solely because a value seems plausible.

## Output Guidance

Human-readable output should be compact and operationally useful:

- State what was parsed.
- List key fixes, navaids, runway data, procedure legs, airway segments, and constraints.
- Highlight unknowns and validation issues.
- Include confidence notes for uncertain extractions.

Machine-readable output should:

- Use stable field names from the templates.
- Use decimal degrees for normalized coordinates.
- Preserve raw coordinate text in `raw`.
- Use `null` for unavailable scalar fields.
- Use empty arrays only when the category is present but contains no entries.
- Include `confidence` fields on extracted objects.
- Include `validation` status and issues.
- Include the required warning field exactly.

## Safety and Copyright Limits

- Do not fetch, scrape, download, or automate access to copyrighted or private charts.
- Do not bypass access controls, login walls, geographic restrictions, or paywalls.
- Do not claim outputs are current or certified.
- Do not produce real-world navigation advice.
- If the source is stale, unofficial, simulator-only, or user-created, label it clearly.

## Reference Documents

- Coordinate formats: `docs/coordinate_formats.md`
- Chart types: `docs/chart_types.md`
- Procedure parsing: `docs/procedure_parsing.md`
- Airway parsing: `docs/airway_parsing.md`
- Validation rules: `docs/validation_rules.md`

## Templates

- Waypoints/navaids: `templates/waypoint_output.yaml`
- Airports/runways: `templates/airport_output.yaml`
- SID/STAR/approach procedures: `templates/procedure_output.yaml`
- Airways/routes: `templates/airway_output.yaml`

