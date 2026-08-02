"""
Builds excel/Sales_Dashboard.xlsx:
  - Raw Data sheet (full transaction table)
  - Region Summary sheet (SUMIFS formulas off Raw Data)
  - Category Summary sheet (SUMIFS formulas off Raw Data)
  - Dashboard sheet (KPI cards + chart referencing the summaries)
"""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="2563EB")
HEADER_FONT = Font(name=FONT, bold=True, color="FFFFFF")
TITLE_FONT = Font(name=FONT, bold=True, size=14)
LABEL_FONT = Font(name=FONT, bold=True, size=11)
CURRENCY_FMT = '$#,##0;($#,##0)'
PCT_FMT = '0.0%'
thin = Side(style="thin", color="D1D5DB")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

df = pd.read_csv("data/sales_data.csv")

wb = Workbook()

# ---------------- Raw Data ----------------
ws = wb.active
ws.title = "Raw Data"
cols = list(df.columns)
for c, col in enumerate(cols, start=1):
    cell = ws.cell(row=1, column=c, value=col)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
for r, row in enumerate(df.itertuples(index=False), start=2):
    for c, val in enumerate(row, start=1):
        ws.cell(row=r, column=c, value=val)
n_rows = len(df) + 1
for c, col in enumerate(cols, start=1):
    ws.column_dimensions[get_column_letter(c)].width = 14
ws.freeze_panes = "A2"

last_row = len(df) + 1

# ---------------- Region Summary ----------------
ws2 = wb.create_sheet("Region Summary")
ws2["A1"] = "Region Summary"
ws2["A1"].font = TITLE_FONT
headers = ["Region", "Revenue", "Profit", "Margin %", "Orders"]
for c, h in enumerate(headers, start=1):
    cell = ws2.cell(row=3, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL

regions = sorted(df["Region"].unique())
for i, region in enumerate(regions, start=4):
    ws2.cell(row=i, column=1, value=region)
    ws2.cell(row=i, column=2, value=f"=SUMIFS('Raw Data'!J2:J{last_row},'Raw Data'!C2:C{last_row},A{i})")
    ws2.cell(row=i, column=3, value=f"=SUMIFS('Raw Data'!L2:L{last_row},'Raw Data'!C2:C{last_row},A{i})")
    ws2.cell(row=i, column=4, value=f"=IFERROR(C{i}/B{i},0)")
    ws2.cell(row=i, column=5, value=f"=COUNTIFS('Raw Data'!C2:C{last_row},A{i})")
    ws2.cell(row=i, column=2).number_format = CURRENCY_FMT
    ws2.cell(row=i, column=3).number_format = CURRENCY_FMT
    ws2.cell(row=i, column=4).number_format = PCT_FMT
    for c in range(1, 6):
        ws2.cell(row=i, column=c).border = BORDER

total_row = 4 + len(regions)
ws2.cell(row=total_row, column=1, value="Total").font = LABEL_FONT
ws2.cell(row=total_row, column=2, value=f"=SUM(B4:B{total_row-1})").number_format = CURRENCY_FMT
ws2.cell(row=total_row, column=3, value=f"=SUM(C4:C{total_row-1})").number_format = CURRENCY_FMT
ws2.cell(row=total_row, column=4, value=f"=IFERROR(C{total_row}/B{total_row},0)").number_format = PCT_FMT
ws2.cell(row=total_row, column=5, value=f"=SUM(E4:E{total_row-1})")
for c in range(1, 6):
    ws2.cell(row=total_row, column=c).font = LABEL_FONT

for c in range(1, 6):
    ws2.column_dimensions[get_column_letter(c)].width = 14

# ---------------- Category Summary ----------------
ws3 = wb.create_sheet("Category Summary")
ws3["A1"] = "Category Summary"
ws3["A1"].font = TITLE_FONT
headers = ["Category", "Revenue", "Profit", "Margin %"]
for c, h in enumerate(headers, start=1):
    cell = ws3.cell(row=3, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL

categories = sorted(df["Category"].unique())
for i, cat in enumerate(categories, start=4):
    ws3.cell(row=i, column=1, value=cat)
    ws3.cell(row=i, column=2, value=f"=SUMIFS('Raw Data'!J2:J{last_row},'Raw Data'!F2:F{last_row},A{i})")
    ws3.cell(row=i, column=3, value=f"=SUMIFS('Raw Data'!L2:L{last_row},'Raw Data'!F2:F{last_row},A{i})")
    ws3.cell(row=i, column=4, value=f"=IFERROR(C{i}/B{i},0)")
    ws3.cell(row=i, column=2).number_format = CURRENCY_FMT
    ws3.cell(row=i, column=3).number_format = CURRENCY_FMT
    ws3.cell(row=i, column=4).number_format = PCT_FMT
    for c in range(1, 5):
        ws3.cell(row=i, column=c).border = BORDER

for c in range(1, 5):
    ws3.column_dimensions[get_column_letter(c)].width = 16

# ---------------- Dashboard ----------------
ws4 = wb.create_sheet("Dashboard", 0)
ws4["B2"] = "Sales Data Analysis Dashboard"
ws4["B2"].font = Font(name=FONT, bold=True, size=18, color="2563EB")
ws4["B3"] = "Regional revenue & profit KPIs"
ws4["B3"].font = Font(name=FONT, italic=True, size=11, color="6B7280")

kpi_labels = ["Total Revenue", "Total Profit", "Profit Margin %", "Total Orders", "Avg Order Value"]
kpi_formulas = [
    "='Region Summary'!B{t}".format(t=total_row),
    "='Region Summary'!C{t}".format(t=total_row),
    "='Region Summary'!D{t}".format(t=total_row),
    "='Region Summary'!E{t}".format(t=total_row),
    "=B7/E7",  # Total Revenue / Total Orders, filled below
]
kpi_fmts = [CURRENCY_FMT, CURRENCY_FMT, PCT_FMT, '#,##0', CURRENCY_FMT]

start_row = 6
ws4.cell(row=start_row, column=2, value="KPI").font = HEADER_FONT
ws4.cell(row=start_row, column=2).fill = HEADER_FILL
ws4.cell(row=start_row, column=3, value="Value").font = HEADER_FONT
ws4.cell(row=start_row, column=3).fill = HEADER_FILL

for i, (label, formula, fmt) in enumerate(zip(kpi_labels, kpi_formulas, kpi_fmts), start=start_row+1):
    ws4.cell(row=i, column=2, value=label).font = LABEL_FONT
    fcell = ws4.cell(row=i, column=3, value=formula)
    fcell.number_format = fmt
    fcell.font = Font(name=FONT, bold=True, size=12)
    for c in (2, 3):
        ws4.cell(row=i, column=c).border = BORDER
# fix AOV formula to reference correct cells (Total Revenue row, Total Orders row)
ws4.cell(row=start_row+5, column=3, value=f"=C{start_row+1}/C{start_row+4}")

ws4.column_dimensions["A"].width = 3
ws4.column_dimensions["B"].width = 22
ws4.column_dimensions["C"].width = 18

# Bar chart: Revenue by Region
bar = BarChart()
bar.title = "Revenue by Region"
bar.style = 10
bar.y_axis.title = "Revenue ($)"
data = Reference(ws2, min_col=2, min_row=3, max_row=3+len(regions))
cats = Reference(ws2, min_col=1, min_row=4, max_row=3+len(regions))
bar.add_data(data, titles_from_data=True)
bar.set_categories(cats)
bar.width = 14
bar.height = 8
ws4.add_chart(bar, "E6")

wb.save("excel/Sales_Dashboard.xlsx")
print("Workbook saved: excel/Sales_Dashboard.xlsx")
