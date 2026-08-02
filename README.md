# Sales Data Analysis Dashboard

Regional business intelligence dashboard tracking revenue and profit KPIs with
interactive visualizations for faster decisions.

**Stack:** SQL · Excel · Power BI · Python

## Overview

This project analyzes two years of regional sales transactions (2024–2025) across
4 regions, 8 products, and 3 categories, and surfaces the KPIs a sales leadership
team would track weekly: revenue, profit, margin, order volume, and rep performance.

| KPI | Value |
|---|---|
| Total Revenue | $8,341,252 |
| Total Profit | $2,843,138 |
| Profit Margin | 34.1% |
| Total Orders | 8,842 |
| Avg Order Value | $943.37 |

## Project structure

```
sales-dashboard/
├── data/
│   └── sales_data.csv          # 8,842-row synthetic transaction dataset
├── sql/
│   ├── schema.sql               # table + indexes for loading into a relational DB
│   └── analysis_queries.sql     # KPI, trend, and leaderboard queries
├── python/
│   ├── generate_data.py         # generates data/sales_data.csv
│   └── analysis.py              # computes KPIs, renders chart images
├── excel/
│   ├── build_workbook.py        # builds the Excel workbook via openpyxl
│   └── Sales_Dashboard.xlsx     # Raw Data, Region/Category Summary, Dashboard tabs
├── powerbi/
│   └── README.md                # DAX measures + report layout to rebuild in Power BI
├── images/                      # chart exports (revenue trend, region, category, top products)
└── requirements.txt
```

## Dashboard preview

**Monthly revenue & profit trend**
![Monthly trend](images/monthly_trend.png)

**Revenue by region**
![Revenue by region](images/revenue_by_region.png)

**Profit margin by category**
![Margin by category](images/margin_by_category.png)

**Top 10 products by profit**
![Top products](images/top_products.png)

## How each layer works

- **SQL** (`sql/`) — schema for loading the CSV into Postgres/SQL Server/MySQL, plus the
  queries behind every KPI, trend line, and leaderboard in the dashboard.
- **Excel** (`excel/`) — a fully formula-driven workbook (`SUMIFS`, no hardcoded results):
  Raw Data → Region Summary → Category Summary → Dashboard (KPI cards + chart), so it
  recalculates automatically if the source data changes.
- **Power BI** (`powerbi/`) — DAX measures and a suggested report layout to rebuild the
  same KPIs as an interactive, shareable dashboard (see `powerbi/README.md`).
- **Python** (`python/`) — `generate_data.py` produces the synthetic dataset;
  `analysis.py` computes the KPI table and renders the chart images above with pandas +
  matplotlib.

## Running it locally

```bash
pip install -r requirements.txt

# 1. Generate the dataset
python python/generate_data.py

# 2. Run the KPI analysis + chart exports
python python/analysis.py

# 3. Rebuild the Excel workbook
python excel/build_workbook.py

# 4. (optional) Load into a database
psql -d salesdb -f sql/schema.sql
psql -d salesdb -c "\copy sales_transactions FROM 'data/sales_data.csv' WITH (FORMAT csv, HEADER true)"
psql -d salesdb -f sql/analysis_queries.sql
```

## Data dictionary

| Column | Description |
|---|---|
| OrderID | Unique transaction identifier |
| OrderDate | Date of sale |
| Region | North / South / East / West |
| SalesRep | Sales representative name |
| Product | Product name |
| Category | Electronics / Furniture / Accessories |
| Quantity | Units sold |
| UnitPrice | List price per unit |
| DiscountPct | Discount applied (0–15%) |
| Revenue | `Quantity × UnitPrice × (1 − DiscountPct)` |
| Cost | `Quantity × UnitCost` |
| Profit | `Revenue − Cost` |

> Note: `data/sales_data.csv` is synthetically generated (see `python/generate_data.py`)
> for demonstration purposes — swap in a real sales export to use this pipeline on
> actual data; the SQL, Excel, and Power BI layers all expect the same column schema.
