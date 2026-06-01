# Procedure Parsing

This guide covers SID, STAR, and instrument approach procedure extraction.

## Procedure Metadata

Capture:

- `procedure_name`
- `procedure_type`: `SID`, `STAR`, `APPROACH`, `DEPARTURE`, `ARRIVAL`, or `unknown`
- `airport_identifier`
- `airport_name`
- `runway`
- `chart_title`
- `source_date`
- `source_page`
- `issuing_authority`
- `navigation_spec`: `conventional`, `RNAV`, `RNP`, `ILS`, `LOC`, `VOR`, `NDB`, or `unknown`

If the chart title says `RNAV (GPS) RWY 18`, set:

```yaml
procedure_type: "APPROACH"
approach_type: "RNAV_GPS"
runway: "18"
```

## Ordered Legs

Each leg should describe the route from one fix or instruction to the next:

```yaml
- sequence: 1
  leg_type: "track_to_fix"
  from: "ALPHA"
  to: "BRAVO"
  course_deg: 184
  course_reference: "magnetic"
  distance_nm: 7.2
  altitude_constraint:
    type: "at_or_above"
    altitude_ft: 3000
    altitude_upper_ft: null
  speed_constraint:
    type: "maximum"
    speed_kt: 210
  confidence: "high"
```

Common leg types:

- `heading_to_altitude`
- `heading_to_intercept`
- `track_to_fix`
- `direct_to_fix`
- `arc`
- `course_to_dme`
- `hold`
- `climb_on_runway_heading`
- `procedure_turn`
- `vectors`
- `unknown`

## Altitude Constraints

Normalize charted restrictions into:

- `at`: exactly the listed altitude.
- `at_or_above`: charted as `3000+`, `at or above 3000`, or underlined depending on chart convention.
- `at_or_below`: charted as `5000-`, `at or below 5000`, or overlined depending on chart convention.
- `between`: charted as a block altitude such as `4000-6000`.
- `recommended`: advisory profile altitude.
- `minimum`: MEA/MOCA/procedure minimum altitude.
- `maximum`: MAA or maximum holding altitude.
- `unknown`: restriction exists but cannot be read.

Always retain raw text when available:

```yaml
altitude_constraint:
  raw: "AT OR ABOVE 3000"
  type: "at_or_above"
  altitude_ft: 3000
  altitude_upper_ft: null
  confidence: "high"
```

## Speed Constraints

Normalize charted speed restrictions:

```yaml
speed_constraint:
  raw: "MAX 210 KT"
  type: "maximum"
  speed_kt: 210
  applies_to: "until BRAVO"
  confidence: "high"
```

Types:

- `maximum`
- `minimum`
- `mandatory`
- `recommended`
- `unknown`

## Approach Procedure Data

For approaches, extract:

- Approach type and runway.
- Final approach course.
- Navaid or channel data.
- IAF, IF, FAF, FAP, MAPt, runway threshold.
- Glidepath angle or descent gradient if printed.
- Threshold crossing height if printed.
- Localizer, glideslope, VOR, NDB, DME, or RNAV frequency/channel where applicable.
- Stepdown fixes and minimum altitudes.
- Missed approach point and missed approach route.

Example missed approach object:

```yaml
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
  confidence: "medium"
```

## SID Procedure Data

For SIDs, extract:

- Runway transition initial headings/tracks.
- Climb gradients and obstacle departure notes.
- Top altitude or filed altitude instructions if printed.
- Departure frequency if present.
- Transition routes and common route merge fixes.
- Speed restrictions.

Do not infer climb gradients from terrain or obstacle data unless explicitly charted.

## STAR Procedure Data

For STARs, extract:

- Enroute transitions.
- Common route.
- Runway or approach transitions.
- Crossing restrictions.
- Speed restrictions.
- Holding notes and lost communication notes if printed.

Do not infer runway assignment or ATC vectors beyond charted notes.

## Holding Patterns

Capture:

- Holding fix.
- Inbound course.
- Turn direction.
- Leg time or distance.
- Minimum and maximum altitude if printed.
- Maximum speed if printed.
- Related procedure phase: `initial`, `intermediate`, `missed_approach`, `arrival`, `enroute`, or `unknown`.

Use `null` for unprinted components.

