# Office Excel Design System & Rules

## 1. Active Triadic Palette (60-30-10 Rule)
- **60% Neutral Canvas:** `#F8FAFC` background, `#FFFFFF` cards, `#0F172A` primary ink, `#64748B` muted ink, `#CBD5E1` hairlines.
- **30% Structural Accent:** `#7B2CBF` (Rich Violet) for primary accents, KPI numbers, chart series, and `#F3E8FF` input tints.
- **10% Semantic Signals:** `#A7C957` (Sage Green) for recommended/positive states (`#E6F2D0` / `#3F5219`) and `#FF6D00` (Amber/Orange) for in-progress/attention states (`#FFF0E5` / `#9A4200`).

## 2. Executive Summary Layout Rules
- `Executive Summary` is always Tab 1.
- Multi-layer stat cards: micro-label, prominent value, `REPT("▰", ...)` share bar, and delta pill.
- Workflow progress bars use `REPT("█", ...)` in `Consolas`.
- Charts remain borderless (`noFill`) with no cluttering gridlines.

## 3. Formula & Protection Rules
- Formula and summary cells are locked via `SheetProtection`.
- Editable assumptions, raw cost inputs, status dropdowns, and widget test percentages remain unlocked.
- Configure A4 landscape/portrait `fitToWidth=1`, `fitToHeight=1` for print/PDF export.
