# Coordinate Formats

This document defines coordinate parsing rules for aviation chart extraction. Always preserve the raw chart text and provide normalized decimal degrees when the coordinate is complete enough to parse.

## Normalized Coordinate Object

```yaml
coordinates:
  raw: "320012N 0345212E"
  latitude_deg: 32.003333
  longitude_deg: 34.87
  format: "compact_dms"
  confidence: "high"
```

Use `null` when a coordinate cannot be parsed:

```yaml
coordinates:
  raw: "unreadable"
  latitude_deg: null
  longitude_deg: null
  format: "unknown"
  confidence: "low"
```

## Hemisphere Handling

- `N` latitude is positive.
- `S` latitude is negative.
- `E` longitude is positive.
- `W` longitude is negative.
- Latitude must be between `-90` and `+90`.
- Longitude must be between `-180` and `+180`.

If hemisphere is missing, do not infer it unless the source explicitly provides a chart area, country context, or coordinate grid that resolves the ambiguity. Mark confidence `medium` or `low` when context is used.

## DMS Coordinates

Common forms:

- `32°00'12"N 034°52'12"E`
- `32 00 12 N 034 52 12 E`
- `N32 00 12 E034 52 12`
- `32-00-12N 034-52-12E`

Formula:

```text
decimal_degrees = degrees + minutes / 60 + seconds / 3600
```

Apply hemisphere sign after conversion.

Example:

```text
32°00'12"N = 32 + 0/60 + 12/3600 = 32.003333
034°52'12"E = 34 + 52/60 + 12/3600 = 34.870000
```

## Decimal Degrees

Common forms:

- `32.003333, 34.870000`
- `32.003333N 034.870000E`
- `N32.003333 E034.870000`
- `-33.946111, 151.177222`

Rules:

- Signed decimal degrees may omit hemisphere letters.
- If both sign and hemisphere are present, they must agree. For example, `-32.0N` is invalid.
- Preserve precision from the source when possible, but normalized output may use up to 6 decimal places.

## Compact Aviation Coordinates

Compact coordinates often omit symbols:

- `320012N 0345212E`
- `3200.2N 03452.2E`
- `N320012 E0345212`
- `512530N 0002741W`

### Compact DMS

Pattern:

```text
DDMMSS[N/S] DDDMMSS[E/W]
```

Example:

```text
320012N 0345212E
latitude: 32 degrees, 00 minutes, 12 seconds North = 32.003333
longitude: 034 degrees, 52 minutes, 12 seconds East = 34.870000
```

### Compact Degrees and Decimal Minutes

Pattern:

```text
DDMM.m[N/S] DDDMM.m[E/W]
```

Example:

```text
3200.2N 03452.2E
latitude: 32 degrees, 0.2 minutes North = 32.003333
longitude: 34 degrees, 52.2 minutes East = 34.870000
```

## Parsing Ambiguity

Use these rules when a coordinate string could match multiple formats:

- Prefer the format explicitly indicated by symbols or chart legend.
- If seconds are present as two integer digits after minutes, parse as DMS.
- If a decimal point appears in the minute field, parse as degrees and decimal minutes.
- If longitude has three degree digits and latitude has two degree digits, parse as aviation compact coordinate.
- If the value cannot be separated into valid degree/minute/second components, mark it unknown.

## Validation Checks

- Latitude degrees cannot exceed 90.
- Longitude degrees cannot exceed 180.
- Minutes must be `0` through `59`.
- Seconds must be `0` through `59.999...`.
- Hemisphere must match axis: `N/S` for latitude, `E/W` for longitude.
- Coordinates for the same airport/procedure should be geographically plausible, but plausibility must not replace source evidence.

