# XLSX Engineering & Reporting

One integrated skill for Excel data processing, workbook engineering, report design, and validation.

## Entry point

- [Integrated XLSX skill](skills/xlsx-processing/SKILL.md) — the single skill entry point.

## Structure

```text
xlsx/
├── README.md
├── skills/xlsx/SKILL.md
├── skills/xlsx-processing/references/
├── templates/
├── generators/
└── examples/
```

Read `skills/xlsx/SKILL.md` first. It routes the task to relevant guidance. Treat the included workbook as a design reference, not a universal template.

## Principles

- Preserve source data and business logic.
- Separate deterministic calculations from narrative interpretation.
- Design for the intended audience and decision.
- Validate the saved workbook before delivery.
- Disclose checks that could not be performed.
