# Chart Types

Use chart type classification to decide which extraction template and parsing rules apply.

## Airport Diagram

Typical content:

- Airport identifier, name, elevation, ARP coordinates.
- Runway layout, runway identifiers, bearings, dimensions, surfaces.
- Taxiways, aprons, hot spots, hold-short points.
- Tower, ground, clearance, ATIS/AWOS/ASOS frequencies.
- Notes about lighting, runway slope, displaced thresholds, declared distances.

Primary output:

- `templates/airport_output.yaml`

Important extraction targets:

- Airport reference point.
- Runway thresholds and endpoints when printed.
- Runway length, width, surface, lighting.
- Frequencies and operational notes.

## Approach Plate

Typical content:

- Procedure title such as `ILS OR LOC RWY 27`.
- Airport, runway, navigation aid, final approach course.
- Plan view, profile view, minima, missed approach text.
- IAF, IF, FAF, MAPt, stepdown fixes, holding patterns.
- Altitude constraints, DME distances, timing, courses, frequencies.

Primary output:

- `templates/procedure_output.yaml`

Important extraction targets:

- Approach type, runway, final approach course.
- Navaid frequency and identifier.
- Ordered route legs.
- Altitudes and speed constraints.
- Missed approach instructions.
- Holding pattern at missed approach fix, if charted.

## SID Chart

Typical content:

- Departure procedure name.
- Runway transitions.
- Climb gradients, initial headings, altitude restrictions.
- Fix sequence and enroute transition points.
- Communication frequencies and textual notes.

Primary output:

- `templates/procedure_output.yaml`

Important extraction targets:

- Procedure name and type `SID`.
- Runway-specific initial legs.
- Transition names.
- Altitude and speed restrictions.
- Climb gradients and obstacle notes when present.

## STAR Chart

Typical content:

- Arrival procedure name.
- Enroute transitions to terminal fixes.
- Runway or approach transitions.
- Crossing restrictions, speed restrictions, holding notes.
- RNAV/RNP requirements when present.

Primary output:

- `templates/procedure_output.yaml`

Important extraction targets:

- Procedure name and type `STAR`.
- Transition names.
- Ordered route segments.
- Crossing altitude and speed constraints.
- Expected runway/approach transition notes.

## Enroute Chart

Typical content:

- Airways, routes, waypoints, navaids.
- Magnetic courses, distances, MEA/MOCA/MRA/MAA.
- Compulsory and non-compulsory reporting points.
- FIR/UIR boundaries, communication frequencies, special-use airspace.

Primary output:

- `templates/airway_output.yaml`

Important extraction targets:

- Airway identifier.
- Ordered segment endpoints.
- Courses and distances.
- Minimum and maximum altitudes.
- Direction restrictions and reporting requirements.

## AIP Text or Tables

Typical content:

- Airport, navaid, runway, procedure, and route data in tabular or textual format.
- Coordinates and frequencies are often more explicit than chart graphics.

Primary outputs:

- `templates/airport_output.yaml`
- `templates/waypoint_output.yaml`
- `templates/procedure_output.yaml`
- `templates/airway_output.yaml`

Important extraction targets:

- Use table headers and units directly.
- Preserve effective date and section references.
- Treat amendment notes as source metadata, not proof that values are current.

