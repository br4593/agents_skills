# Validation Rules

Apply validation after extraction and before final output. Validation should identify issues; it should not cause invented corrections.

## Coordinate Ranges

- Latitude must be from `-90` to `+90` degrees inclusive.
- Longitude must be from `-180` to `+180` degrees inclusive.
- DMS minutes must be `0` through `59`.
- DMS seconds must be `0` through less than `60`.
- Hemisphere letters must match coordinate axis.

## Frequency Ranges

Use these practical validation ranges. Local publications may have exceptions, but values outside these ranges should be flagged.

### VOR

- Range: `108.00` to `117.95` MHz.
- Usually uses 50 kHz channel spacing.
- Frequencies from `108.00` to `111.95` MHz may overlap with localizer allocations; classify by chart label, not frequency alone.

### ILS / Localizer

- Range: `108.10` to `111.95` MHz.
- Typical localizer frequencies use odd tenths, such as `108.10`, `108.15`, `108.30`, depending on channel plan.
- Glideslope frequency is normally paired and often not printed; do not invent it.

### ATC / COM

- Common civil VHF COM range: `118.000` to `136.975` MHz.
- Some regions use `8.33 kHz` spacing.
- Emergency frequency `121.500` MHz is valid.
- Military UHF frequencies may appear outside this range; label as `UHF` if charted and do not force VHF validation.

### NDB

- Common NDB range: `190` to `535` kHz.
- Some regions historically used values outside this range; flag but do not discard if clearly charted.

## Course and Bearing Validation

- Course, bearing, radial, and track values must be from `0` to `360` degrees.
- Prefer `360` for north when charted as `360`; do not normalize to `0` unless the output consumer requires it.
- Identify reference as `magnetic`, `true`, `grid`, or `unknown`.

## Distance Validation

- Nautical mile distances must be non-negative.
- Leg distances of `0` should be flagged unless they represent a runway threshold, colocated fix, or charted zero-distance DME.
- Do not derive missing distances unless requested.

## Altitude Validation

- Altitudes in feet should be numeric when parsed.
- Flight levels should be normalized where useful:

```yaml
raw: "FL190"
altitude_ft: 19000
reference: "standard_pressure"
```

- Negative airport elevations are valid when clearly charted.
- Procedure altitude constraints should not be assumed to be terrain clearance outside the chart context.

## Speed Validation

- Speed constraints should be positive knots indicated airspeed unless charted otherwise.
- Flag speeds below `30 kt` or above `350 kt` for terminal procedures unless clearly charted.

## Identifier Validation

- ICAO airport identifiers are commonly 4 alphanumeric characters.
- IATA identifiers are commonly 3 letters.
- FAA/local identifiers may be 3 to 5 alphanumeric characters.
- Waypoint names are often 5 letters, but do not reject other charted identifiers.
- Navaid identifiers are usually 1 to 3 alphanumeric characters.

## Required Output Checks

Every final machine-readable extraction must include:

```yaml
warning: "NOT FOR REAL-WORLD NAVIGATION. Verify against current official aviation publications."
```

Every extracted object should include:

```yaml
confidence: "high"
```

Allowed confidence values:

- `high`
- `medium`
- `low`

Validation status should be one of:

- `passed`
- `passed_with_warnings`
- `failed`
- `not_checked`

Unknown data:

- Machine-readable scalar unknown: `null`
- Human-readable unknown: `"unknown"`
- Do not fill missing values from memory, external databases, or assumptions unless the user explicitly supplies the data.

