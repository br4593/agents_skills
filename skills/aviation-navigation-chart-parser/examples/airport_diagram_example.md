# Airport Diagram Example

This example shows a realistic airport diagram extraction from a user-provided diagram. Values are sample research data, not navigation data.

## Human-Readable Summary

Parsed sample airport `ZZZZ Example International` with ARP coordinates, two runway ends, communication frequencies, taxiways, and one hot spot. Runway threshold coordinates were visible for runway `09` but not for runway `27`, so the runway `27` threshold coordinate fields are `null`.

## Machine-Readable Output

```yaml
warning: "NOT FOR REAL-WORLD NAVIGATION. Verify against current official aviation publications."
source:
  title: "ZZZZ Airport Diagram"
  file_name: "sample_airport_diagram.pdf"
  source_date: "unknown"
  issuing_authority: "Example Authority"
  page: "AD-2"
  extraction_notes:
    - "Sample data for parser documentation."
human_readable_summary:
  text: "Sample airport diagram extraction with ARP, runway, frequency, taxiway, and hot spot data."
  unknowns:
    - "Runway 27 threshold coordinates not visible."
airport:
  identifier:
    icao: "ZZZZ"
    iata: "ZZZ"
    local: null
  name: "Example International"
  city: "Example City"
  country: "ZZ"
  elevation_ft: 180
  arp_coordinates:
    raw: "320012N 0345212E"
    latitude_deg: 32.003333
    longitude_deg: 34.87
    format: "compact_dms"
    confidence: "high"
  magnetic_variation: "4E"
  confidence: "high"
frequencies:
  - type: "ATIS"
    name: "Example ATIS"
    value_mhz: 126.40
    value_khz: null
    hours: "H24"
    notes: null
    validation:
      status: "passed"
      issues: []
    confidence: "high"
  - type: "TOWER"
    name: "Example Tower"
    value_mhz: 118.70
    value_khz: null
    hours: "H24"
    notes: null
    validation:
      status: "passed"
      issues: []
    confidence: "high"
  - type: "GROUND"
    name: "Example Ground"
    value_mhz: 121.90
    value_khz: null
    hours: null
    notes: null
    validation:
      status: "passed"
      issues: []
    confidence: "high"
runways:
  - designator: "09"
    length_ft: 8200
    width_ft: 150
    surface: "asphalt"
    lighting: "HIRL"
    bearing_deg: 094
    bearing_reference: "magnetic"
    threshold_coordinates:
      raw: "320010N 0344712E"
      latitude_deg: 32.002778
      longitude_deg: 34.786667
      format: "compact_dms"
      confidence: "high"
    displaced_threshold_ft: null
    elevation_ft: 170
    slope: null
    declared_distances:
      toda_ft: 8200
      tora_ft: 8200
      asda_ft: 8200
      lda_ft: 8000
    notes:
      - "PAPI left side"
    validation:
      status: "passed"
      issues: []
    confidence: "high"
  - designator: "27"
    length_ft: 8200
    width_ft: 150
    surface: "asphalt"
    lighting: "HIRL"
    bearing_deg: 274
    bearing_reference: "magnetic"
    threshold_coordinates:
      raw: null
      latitude_deg: null
      longitude_deg: null
      format: "unknown"
      confidence: "low"
    displaced_threshold_ft: 200
    elevation_ft: 180
    slope: null
    declared_distances:
      toda_ft: 8200
      tora_ft: 8200
      asda_ft: 8200
      lda_ft: 7900
    notes:
      - "PAPI right side"
    validation:
      status: "passed_with_warnings"
      issues:
        - "Threshold coordinates not visible."
    confidence: "medium"
taxiways:
  - identifier: "A"
    notes:
      - "Parallel taxiway north of runway."
    confidence: "high"
  - identifier: "B"
    notes:
      - "Connector taxiway to apron."
    confidence: "high"
hotspots:
  - identifier: "HS1"
    description: "Runway holding position near Taxiway B."
    location: "Taxiway B / RWY 09-27 intersection"
    confidence: "medium"
validation:
  status: "passed_with_warnings"
  issues:
    - "Runway 27 threshold coordinate missing in source."
    - "Sample data only; not sourced from an official current chart."
```

