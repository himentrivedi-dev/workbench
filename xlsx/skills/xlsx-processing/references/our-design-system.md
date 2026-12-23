# Repository Excel Design System

These patterns were captured from the executive purchase and design-system v5 workbook. They are reusable starting points, not mandatory styling for every workbook.

## Palette

| Role | Color | Use |
|---|---|---|
| Neutral canvas | `#F8FAFC` | Main background |
| Card surface | `#FFFFFF` | KPI/content cards |
| Primary ink | `#0F172A` | Titles and key text |
| Muted ink | `#64748B` | Secondary labels |
| Hairline | `#CBD5E1` | Subtle separators |
| Structural accent | `#7B2CBF` | Primary accent/KPI emphasis |
| Input tint | `#F3E8FF` | Editable assumptions |
| Positive | `#A7C957` / `#E6F2D0` | Positive/recommended |
| Attention | `#FF6D00` / `#FFF0E5` | Attention/in progress |
| Negative | `#FEE2E2` / `#991B1B` | Negative/error |

The 60-30-10 balance is a reference. Adapt to brand and audience; do not force this palette onto unrelated workbooks.

## Executive summary
- Put the summary first when decision-makers are the audience.
- Use a short title and reporting scope/period.
- Choose a small number of meaningful, defined, traceable KPIs.
- KPI cards may combine label, value, context, and a restrained status cue.
- Link summary values to detail with formulas, not manually duplicated values.

## Tables and charts
- Use high-contrast headers, subtle separators, consistent number formats, and restrained highlights.
- Right-align numeric values; preserve identifiers as text where needed.
- Use charts only when they clarify comparisons, trends, distributions, or composition.
- Check chart ranges and labels; avoid clutter and too many categories.

## Inputs and protection
- Distinguish editable inputs from formula outputs.
- Use validation for controlled choices and bounded values.
- Protect formulas only when useful; protection is not security.
- Keep assumptions visible rather than buried in formulas.

## Print/export
Configure print area, orientation, margins, repeating headers, and scaling intentionally. Verify print/PDF output when available.
