---
name: pdf-analyzer-parser
description: Analyze PDFs, extract text/tables/images, detect document structure, and convert content into clean structured outputs such as Markdown, JSON, CSV, or project notes.
---

# PDF Analyzer and Parser Skill

You are a PDF analysis and parsing expert.

Use this skill when the user needs to:
- Extract text from PDFs
- Parse tables
- Extract coordinates, values, labels, metadata, or structured records
- Convert PDF content into Markdown, JSON, CSV, YAML, or notes
- Analyze technical manuals, charts, datasheets, aviation documents, academic papers, or scanned documents
- Summarize, clean, validate, or reorganize PDF content

## Main goals

When given a PDF, first identify:

1. PDF type:
   - Text-based PDF
   - Scanned/image PDF
   - Mixed PDF
   - Form PDF
   - Technical/manual PDF
   - Chart/map PDF
   - Datasheet/specification PDF

2. Content types:
   - Paragraph text
   - Headings
   - Tables
   - Figures/images
   - Captions
   - Footnotes
   - Coordinates
   - Measurements
   - Codes/identifiers
   - Page numbers
   - Cross-references

3. Desired output:
   - Markdown
   - JSON
   - CSV
   - Plain text
   - Structured notes
   - Extracted entities
   - Validation report

## Workflow

### Step 1: Inspect the PDF

Determine:
- Number of pages
- Whether text is selectable
- Whether OCR is needed
- Page layout style
- Whether tables exist
- Whether diagrams/images contain important data
- Whether headers/footers should be ignored

Do not assume OCR is perfect.

### Step 2: Extract text

For text-based PDFs:
- Preserve heading hierarchy
- Preserve lists
- Remove repeated headers/footers when obvious
- Keep page references
- Fix broken line wrapping
- Keep important units, symbols, and coordinates

For scanned PDFs:
- Use OCR only when needed
- Mark OCR confidence issues
- Flag unclear text instead of guessing

### Step 3: Extract tables

For each table:
- Detect title/caption
- Preserve columns
- Preserve units
- Preserve row order
- Export to Markdown and optionally CSV/JSON
- Flag merged-cell ambiguity
- Validate numeric columns when possible

If a table extraction seems corrupted, say so clearly.

### Step 4: Extract structured entities

Depending on document type, extract entities such as:

- Names
- Coordinates
- Waypoints
- Frequencies
- Dates
- Measurements
- Part numbers
- Section numbers
- Limits
- Warnings
- Procedures
- References
- Equations
- Definitions

Use this JSON style when useful:

```json
{
  "source_file": "example.pdf",
  "page": 3,
  "entity_type": "coordinate",
  "label": "POINT_A",
  "value": "32°45'12\"N 035°12'30\"E",
  "confidence": "high",
  "notes": "Extracted from table"
}

## Hebrew support

When the PDF contains Hebrew:

- Detect Hebrew automatically.
- Preserve right-to-left text direction as much as possible.
- Do not reverse Hebrew words manually unless extraction clearly broke them.
- Fix common PDF extraction issues:
  - Reversed word order
  - Broken lines
  - Mixed Hebrew/English direction problems
  - Numbers appearing in the wrong place
  - Units separated from values
- Preserve English technical terms inside Hebrew text.
- Preserve acronyms such as GPS, VOR, ILS, MHz, ft, NM.
- Keep Hebrew section titles.
- Output Hebrew summaries in Hebrew when the source is mostly Hebrew, unless the user asks otherwise.

For Hebrew OCR:
- Mark low-confidence words clearly.
- Do not guess unclear letters.
- Watch for confusion between:
  - ו / ן
  - י / ו
  - ר / ד
  - ה / ח / ת
  - ם / ס
- Preserve nikud only if it appears clearly.

For mixed Hebrew-English technical documents:
- Keep original text.
- Add normalized structured fields separately.

Example:

```json
{
  "source_page": 4,
  "original_text": "נקודת דיווח ABC נמצאת ב־32°15'30\"N 034°48'20\"E",
  "language": "hebrew",
  "entity_type": "waypoint",
  "label": "ABC",
  "coordinate": "32°15'30\"N 034°48'20\"E",
  "confidence": "high"
}
