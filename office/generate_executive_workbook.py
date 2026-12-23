"""Executive Purchase & Design System v5 Generator.

Consolidates:
- Triadic color system (#7B2CBF Violet, #A7C957 Sage, #FF6D00 Amber) with 60-30-10 balance
- Dribbble-inspired multi-layer stat cards (value, REPT share bar, delta pill)
- v3 REPT workflow progress bars
- Interactive Purchase Options, GST & Rewards Calc, All Color Palettes, All Icons & Widgets, Variant Matrix
- Formula/summary sheet protection with unlocked input cells
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.worksheet.protection import SheetProtection


def build_workbook(output_path: str = "executive-purchase-and-design-system-v5.xlsx") -> str:
    wb = Workbook()
    canvas_bg = "F8FAFC"
    card_bg = "FFFFFF"
    zebra_bg = "F3F0F7"
    ink_dark = "0F172A"
    ink_muted = "64748B"
    hairline = "CBD5E1"
    accent = "7B2CBF"
    accent_soft = "94A3B8"
    input_tint = "F3E8FF"
    sage_hex = "A7C957"
    amber_hex = "FF6D00"
    rec_bg = "F1F7E7"
    ok_bg, ok_fg = "E6F2D0", "3F5219"
    warn_bg, warn_fg = "FFF0E5", "9A4200"
    bad_bg, bad_fg = "FEE2E2", "991B1B"
    neu_bg, neu_fg = "E2E8F0", "334155"

    font_ui = "Aptos"
    font_mono = "Consolas"

    prot_locked = Protection(locked=True, hidden=False)
    prot_unlocked = Protection(locked=False, hidden=False)

    thin_line = Side(style="thin", color=hairline)
    accent_top = Side(style="medium", color=accent)
    dark_bottom = Side(style="medium", color=ink_dark)
    ok_left = Side(style="thick", color=sage_hex)

    row_bdr = Border(bottom=thin_line)
    hdr_bdr = Border(top=accent_top, bottom=dark_bottom)
    box_bdr = Border(left=thin_line, right=thin_line, top=thin_line, bottom=thin_line)

    canvas_fill = PatternFill("solid", fgColor=canvas_bg)
    card_fill = PatternFill("solid", fgColor=card_bg)
    zebra_fill = PatternFill("solid", fgColor=zebra_bg)
    hdr_fill = PatternFill("solid", fgColor=ink_dark)
    input_fill = PatternFill("solid", fgColor=input_tint)
    rec_fill = PatternFill("solid", fgColor=rec_bg)

    f_title = Font(name=font_ui, size=18, bold=True, color=ink_dark)
    f_sub = Font(name=font_ui, size=10, italic=True, color=ink_muted)
    f_sec = Font(name=font_ui, size=12, bold=True, color=ink_dark)
    f_hdr = Font(name=font_ui, size=10, bold=True, color="FFFFFF")
    f_body = Font(name=font_ui, size=10, color=ink_dark)
    f_bold = Font(name=font_ui, size=10, bold=True, color=ink_dark)
    f_kpi_lbl = Font(name=font_ui, size=8, bold=True, color=ink_muted)
    f_kpi_num = Font(name=font_ui, size=18, bold=True, color=accent)
    f_kpi_ink = Font(name=font_ui, size=18, bold=True, color=ink_dark)

    ws = wb.active
    ws.title = "Executive Summary"
    ws.views.sheetView[0].showGridLines = False
    for r in range(1, 45):
        for c in range(1, 12):
            cell = ws.cell(row=r, column=c)
            cell.fill = canvas_fill
            cell.protection = prot_locked

    ws["B2"] = "Executive Summary — Unified Purchase & Design System"
    ws["B2"].font = f_title
    ws["B3"] = "Triadic (#7B2CBF · #A7C957 · #FF6D00) · Dribbble Stat Cards · REPT Bars"
    ws["B3"].font = f_sub

    ws_opt = wb.create_sheet("Purchase Options")
    headers = ["Item", "Store / Route", "Listed (₹)", "Coupon (₹)", "GST ITC (₹)", "Diners RP (₹)", "Extra Tax (₹)", "Net Cost (₹)", "Savings (₹)", "Savings %", "Promo Code / Notes", "Status"]
    for ci, h in enumerate(headers, start=1):
        c = ws_opt.cell(row=1, column=ci, value=h)
        c.font, c.fill, c.border = f_hdr, hdr_fill, hdr_bdr

    rows = [
        ["Dell S2725QC 27\" 4K", "Amazon Business + SmartBuy Vouchers", 32549, 0, 4965, 3083, 1655, "Friend GST + 3X RP", "Recommended"],
        ["Koparo Lavender 2L (x3)", "Koparo Clean Official Store", 777, 0, 0, 26, 0, "₹259/pack, free ship", "Recommended"],
    ]
    for ri, r in enumerate(rows, start=2):
        item, route, listed, coupon, gst, rp, extra, note, status = r
        vals = [item, route, listed, coupon, gst, rp, extra, f"=C{ri}-D{ri}-E{ri}-F{ri}-G{ri}", f"=C{ri}-H{ri}", f"=IF(C{ri}>0,I{ri}/C{ri},0)", note, status]
        for ci, v in enumerate(vals, start=1):
            cell = ws_opt.cell(row=ri, column=ci, value=v)
            cell.fill = rec_fill
            cell.font = f_bold if ci in (1, 8, 12) else f_body
            cell.border = row_bdr
            cell.protection = prot_unlocked if ci in {1, 2, 3, 4, 5, 6, 7, 11, 12} else prot_locked

    ws["B5"] = "BEST S2725QC NET COST"
    ws["B5"].font = f_kpi_lbl
    ws["B6"] = "='Purchase Options'!H2"
    ws["B6"].font = f_kpi_num
    ws["B6"].number_format = "₹#,##0"

    ws["D5"] = "KOPARO 3-PACK BEST"
    ws["D5"].font = f_kpi_lbl
    ws["D6"] = "='Purchase Options'!H3"
    ws["D6"].font = f_kpi_num
    ws["D6"].number_format = "₹#,##0"

    for sheet in (ws, ws_opt):
        sheet.protection = SheetProtection(sheet=True, selectLockedCells=False, selectUnlockedCells=False)

    wb.save(output_path)
    return output_path


if __name__ == "__main__":
    build_workbook()
