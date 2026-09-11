# Purpose-specific printing and delivery guide

Write `PRINTING.md` for a person preparing this exact part. Replace every example with actual values or an explicitly unresolved value; never deliver a generic template as the finished instructions.

## Contents of PRINTING.md

1. **Part and intended use:** function, dimensions in mm, quantities, contact/load assumptions, measured versus inferred dimensions, and relevant environmental constraints.
2. **Files:** relative clickable links to editable source, final print exports, geometry preview, validation report and `assembly/ASSEMBLY.pdf` when applicable. Identify exactly which file to import. For multiple pieces list names and quantities; distinguish assembly STEP, unsliced mesh 3MF and configured slicer project 3MF. If no assembly is required, state that the assembly manual is not applicable.
3. **Printer setup:** make/model, nozzle diameter/material, plate, material system, filament brand/type when known, slicer/version. Distinguish confirmed setup from proposed configuration. Reuse the user's specified machine rather than recommending another by default.
4. **Material choice:** explain how the proposed material fits the use and printer. Identify uncertainty, such as an unknown temperature requirement or untested flexible fit. Check nozzle/feeder/dryer compatibility separately for multi-material equipment. If the chosen material is not available, ask when the substitution materially changes the model.
5. **Print orientation:** name the face that touches the bed; explain load direction, finish and support tradeoffs. State whether that orientation is already baked into the export. Supply an orientation preview if prose could be ambiguous.
6. **Concrete settings:** provide values for the applicable rows below and explain deliberate changes from the chosen preset. If an essential value depends on missing user information, ask before finalizing; preliminary guidance must remain labeled preliminary.
7. **Preparation and operation:** plate preparation per its instructions, relevant material drying, import/units, nozzle/profile check, object/slot assignment, slice-preview checks, and first-layer inspection. Do not provide universal drying temperatures or cleaning chemicals for all materials/plates.
8. **After printing:** cooling/removal, support removal, and a functional/fit check tied to the intended use. When assembly is required, link the graphical manual instead of duplicating its full procedure, while calling out any prerequisite such as a fit coupon. Specify where a small coupon or test fit precedes final production.
9. **Evidence:** manufacturer/preset links or local profile paths and access/version dates, what was actually validated, and any limitations. Describe time/weight as slicer estimates only when measured by a real slice; otherwise omit or explicitly label rough estimates.
10. **Rebuilding:** exact source entrypoint, command or native-CAD steps, tool version, parameters, dependencies, and export locations. A fresh rebuild should not depend on the agent's temporary workspace.

## Print-settings table

| Setting | What to provide |
|---|---|
| Machine/nozzle/plate | Exact selected configuration |
| Filament | Exact type/profile and colors or material roles |
| Layer heights | First and normal layers; adaptive layers if used |
| Walls | Perimeter count and resulting nominal thickness |
| Top/bottom | Layer counts or thickness consistent with layer height |
| Infill | Pattern and percentage, linked to use |
| Temperatures | Nozzle/bed values from compatible material/plate preset |
| Speed/flow | Named process preset plus meaningful overrides; respect volumetric limit |
| Cooling | Material/geometry-specific preset and overrides |
| Supports | None or type, placement, interface and removal access |
| Adhesion | Skirt/brim/raft choice and dimensions when applicable |
| Fit | Clearances/compensation and calibration status |
| Multi-material | Slot/part mapping, prime tower, flushing strategy when relevant |

Include only applicable settings; for untouched controls, cite the exact preset rather than copying hundreds of values. Nozzle/bed maximum ratings are not recommended temperatures. Avoid universal advice like 100% infill for every functional part; shell geometry, orientation and layer adhesion also govern performance. If a slicer was not run, say these are recommended starting settings, not slicer-verified settings.

## Use-driven decisions

These are design considerations, not fixed recipes:

- **Decorative:** prioritize visible surfaces, detail survival and easy support removal.
- **Load-bearing bracket:** establish load/mount geometry, orient layers to reduce separation at the stressed region, consider ribs/fillets and suitable material. Do not invent a certified load capacity.
- **Fitted enclosure/adapter:** preserve measured interfaces, hole spacing, fastener access and clearance; use a fit coupon for uncertain interfaces.
- **Outdoor/hot/wet:** use specific environmental requirements and material data; appearance alone cannot select the polymer.
- **Flexible part:** identify required flex/fit and compatible feeding path; material substitution can require geometry changes.
- **Optical/backlit part:** validate actual filament transmission, wall isolation, material changes and orientation with a coupon; a render does not establish optical performance.

## Validation report

Record actual filenames and dimensions plus pass/fail/not-run for: CAD validity (if applicable), final mesh topology, size/units, critical interfaces, build-volume placement, rendered preview inspection, assembly-manual applicability and rendered-page inspection, slicing/profile verification, layer/toolpath inspection and physical fit/function. Explain any intended contact/intersections in assemblies. Do not present geometric analysis as a load test, an unsliced 3MF as checked toolpaths, a graphical manual as proof of physical fit, or one variant's validation as evidence for another.
