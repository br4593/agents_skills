# Graphical assembly manual

Create this deliverable only when the finished object requires assembly: printed parts must be joined, hardware/electronics must be installed, or post-print operations have a meaningful order or orientation. A one-piece print, or a trivial support-removal step, does not need a manual.

## Deliverables

- `assembly/ASSEMBLY.pdf`: the human-facing manual, suitable for viewing on screen and ordinary A4 or Letter printing.
- Editable source artwork in `assembly/source/` (for example SVG, a scripted vector document, or a maintainable document source) plus an exact rebuild command or export procedure.
- Geometry-derived images used by the manual in `assembly/images/`. Reuse project preview assets only when they clearly show the required action.

Do not substitute prose-only instructions or a concept illustration for the graphical manual. Keep text concise and let annotated views carry the procedure.

## Required content

1. Identify the model/revision and show the completed assembly.
2. List every printed part and quantity using names that exactly match the print files. List required purchased hardware, tools, adhesives, inserts, wiring or consumables separately.
3. Show an exploded overview when more than one component is joined. Use callouts or consistent labels to map each item to the parts list.
4. Present numbered steps in installation order. Each step must show the relevant geometry, insertion direction and final position; add rotation arrows, alignment marks, section views or detail enlargements where they remove ambiguity.
5. State fit-critical cautions at the affected step, such as testing a coupon first, avoiding over-tightening, observing polarity, allowing adhesive cure time, or keeping a moving joint free. Include only cautions supported by the actual design and selected materials.
6. End with a visual completion and function check tied to the intended use.

If multiple valid configurations exist, illustrate each branch or clearly identify which configuration the delivered manual covers. For symmetric or handed parts, show how to distinguish them. Do not rely on color alone for part identity or direction.

## Production and validation

Derive assembly views from the final CAD or exported meshes. An exploded pose may be created specifically for documentation, but must preserve actual part shapes, interfaces and orientation. Keep callouts outside important geometry, use readable type and line weights, and maintain sufficient contrast in grayscale.

Render the final PDF to images and inspect every page for clipping, missing glyphs/assets, unreadable labels, wrong page order and stale geometry. Cross-check the manual against `brief.json`, the final export filenames, part quantities, hardware list and `PRINTING.md`. Record these checks and any unverified physical-fit or assembly assumptions in `reports/validation.md`; a visually correct manual is not proof of physical fit.
