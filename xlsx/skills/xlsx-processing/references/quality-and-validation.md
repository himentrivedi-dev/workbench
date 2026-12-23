# XLSX Quality and Validation

## Data integrity
- Compare source/output row counts, key identifiers, and relevant aggregates.
- Check unexpected blanks, duplicate keys, type coercion, truncation, and date shifts.
- Preserve leading zeros in identifiers using text types.
- Check formulas for broken references, inconsistent ranges, and hard-coded values.
- Reconcile totals independently where practical.

## Workbook integrity
- Reopen the saved output.
- Check sheet names/order, formulas, named ranges, tables, filters, merged cells, hidden content, freeze panes, validations, conditional formatting, charts, and protection.
- Test empty input, one row, missing values, zero denominators, negative values, and expected maximum size.
- openpyxl writes formulas but does not calculate them. Use Excel/LibreOffice or another calculation engine to verify recalculated values; otherwise disclose the limitation.

## Visual/usability checks
- Inspect in a spreadsheet application when possible.
- Check formats, widths, heights, alignment, wrapping, contrast, chart readability, dropdowns, unlocked inputs, and protected formulas.
- Check print/PDF layout only when requested.

## Delivery note
Report what changed, what was preserved, checks passed, and what could not be checked.
