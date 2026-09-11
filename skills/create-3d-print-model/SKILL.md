---
name: create-3d-print-model
description: Create or revise 3D-printable models and parts in a new project folder with editable sources, manufacturing exports, geometry-derived previews, printer-specific instructions, and a graphical assembly manual when assembly is required. Ask for missing intended use or printer information before making dependent design and print-setting choices.
---

# Create a 3D print model

Deliver the actual model package, not only modeling advice or a concept image. This skill covers the complete brief → CAD/mesh → preview → print-instructions workflow. It does not prescribe one CAD engine or one printer for every user.

## Establish the brief

**If the intended use is not specified in the request or relevant conversation context, ask what the model/part will be used for. Do not infer functional requirements from its name or appearance. Wait for this answer before finalizing dependent geometry, material, orientation, or settings.** A stated use such as a decorative figurine, indoor organizer, or bracket holding a named object is enough to start; ask for further constraints only when they affect the design.

**If the user's printer is not specified or already known in relevant context, ask for its make and model.** Reuse answers already given. For this user's current context, the confirmed printer is **Bambu Lab P1S with AMS 2 Pro**, stated 2026-09-05. Announce that setup as the working assumption unless the user specifies another printer. Do not assume the installed nozzle, plate, material, or hardware upgrades are stock. A different user or conflicting equipment context requires resolving the printer again.

Bundle missing essentials into one concise question where practical. Continue independent work such as checking input files and tools while awaiting answers, but do not treat silence as an answer. For functional parts, clarify critical dimensions, mating geometry, loads, mounting and fit when missing. For heat/outdoor/wet/flexible/optical use, obtain the relevant requirement rather than inventing a rating. Do not ask users to answer an exhaustive questionnaire for a simple ornament.

Record confirmed requirements, user measurements, assumptions and unresolved items separately in `brief.json`. Ask about the installed nozzle or material when it changes feature survival, strength, compatibility or final settings. Low-impact unspecified aesthetic choices can use clearly stated defaults. Do not silently purchase materials or change the printer setup.

## Create a separate project

For each new model request, create a **new, descriptive folder** under the user's chosen parent, otherwise the current working directory. Never overwrite an existing model folder. Use `scripts/new_project.py` for collision-safe creation:

```bash
python3 /path/to/this/skill/scripts/new_project.py --parent /chosen/parent --name cable-guide --usage 'Guide a desk cable' --printer 'Bambu Lab P1S' --material-system 'AMS 2 Pro'
```

The helper creates directories and a brief only; it does not create CAD or satisfy delivery. Complete every required artifact below. For an explicit revision of an existing project, follow the user's requested location and preserve the prior deliverable; otherwise create a new revision folder. Copy supplied inputs without changing the originals, and keep build dependencies project-local when needed.

```text
<model-name>/
  brief.json
  inputs/                  # provided drawings, dimensions, source art, etc.
  source/                  # editable native CAD or generation code + parameters
  exports/                 # manufacturing meshes and applicable CAD exports
  previews/                # actual geometry renders/screenshots
  assembly/                # graphical manual and editable artwork, when applicable
  reports/validation.md
  PRINTING.md
```

Stable internal names make packages easy to navigate. A pre-existing folder gets a numbered suffix; no cleanup or reuse is implicit. Optional directories can remain empty when unused.

## Model for the intended use

Choose available tools that fit the geometry: parametric solid CAD for dimensioned mechanical parts, or a mesh/sculpting workflow for organic forms. Keep editable source and an exact rebuild command, tool version and any required dependency list. Use clear parameters and explicit millimeter units for mechanical dimensions; STL is unitless, so document import units.

Use intended loads and contacts to choose geometry, material and print orientation together. Consider layer-direction weakness, wall thickness, holes, clearances, bridges, overhangs, contact surfaces, assembly access and build-volume limits. Print-fit tolerance values are starting allowances unless measured on this printer/material. Supply a small fit/strength/optical coupon when a critical unknown would otherwise require a full print.

Use the available `bambu-p1s-expert` skill for this user's P1S/AMS equipment constraints and source-backed settings. For another printer, use its appropriate expert reference or official documentation. If that skill is unavailable, retrieve the needed manufacturer documentation directly; do not fail merely because an optional companion skill is missing.

For a dimensioned SVG backlit panel, use `create-backlit-panels` when available. Put that workflow's own output tree within this new project folder, preserve its manifest and file contract, and link its final models/previews from `PRINTING.md`; do not rename or flatten its managed outputs to fit the generic tree.

## Generate and inspect deliverables

Required for every completed model package:

- **Editable source:** native CAD file and/or runnable generator with parameters. Include all local dependencies needed to reproduce it; do not leave references to disposable temporary inputs.
- **Printable export:** at least STL or 3MF. Prefer 3MF for explicit units, aligned assemblies and material assignments. Export STEP as well for mechanical BREP parts when the CAD engine supports it. Do not rename mesh data as STEP or imply an STL preserves colors.
- **Preview:** at least one PNG rendered from the actual final CAD/export or captured from its viewer. Show an informative isometric view and add another view or section for hidden functional features. Inspect the image for framing, missing parts, orientation and geometry. A generated concept illustration is not a model preview. An interactive viewer is optional and does not replace the PNG.
- **Graphical assembly manual, when applicable:** if the delivered object requires two or more parts to be joined, hardware/electronics to be installed, or a non-obvious ordered post-print assembly, create `assembly/ASSEMBLY.pdf` and editable source artwork. Follow [references/assembly-guide.md](references/assembly-guide.md). Use views derived from the final model geometry, not an imagined concept. If no assembly is required, omit the folder and state `Assembly manual: not applicable` in `PRINTING.md` and the validation report.
- **Printing instructions:** complete `PRINTING.md` using [references/delivery-guide.md](references/delivery-guide.md), customized to use, printer, material and geometry.
- **Validation report:** describe checks actually performed and unresolved limits; distinguish CAD/mesh validation, slicer validation and physical testing.

Validate final exported geometry, not just the generator: bounding dimensions, units, expected solids/components, closed/manifold meshes, degenerate faces and unintended intersections as applicable. Check critical dimensions against the brief. Ensure multi-part exports share the intended coordinate frame. For an assembly, verify that manual part labels, quantities, orientation and step order match the final exports and that the rendered PDF is legible and complete.

When a compatible slicer is available, slice using the user's printer, nozzle, plate and material profiles. Inspect first layer, thin walls, bridges/support contacts, material changes and other critical layers. Record exact slicer/profile versions and adjustments. A geometric 3MF is not necessarily a configured slicer project; label the distinction. Save a configured project when supported. Generate machine-ready G-code only after the exact configuration is established and the actual toolpaths have been checked; it is not a mandatory deliverable.

If a needed tool is missing, try an appropriate available fallback or project-local installation within session permissions. If a required artifact cannot be created, report that precise limitation, keep useful completed work, and do not claim the package is complete. Do not substitute an empty file, mock render or untested export.

## Deliver

Check that every required file exists, that instructions point to the final selected version, and that the preview represents that version. Link the project folder, primary print file, preview, `PRINTING.md`, and the graphical assembly manual when applicable in the final response. State the chosen material/orientation briefly and the achieved validation level. Surface remaining user-dependent constraints without adding unrelated warnings. Creation of a model does not itself authorize sending a print job to hardware.
