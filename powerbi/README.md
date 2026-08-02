# Power BI Setup

Power BI's `.pbix` format is a binary file tied to a live Desktop session, so it can't be
generated as code — this folder gives you everything needed to rebuild the report in a
few minutes.

## 1. Get data
- Open **Power BI Desktop** → Get Data → Text/CSV → select `data/sales_data.csv`
  (or point it at your database using `sql/schema.sql` + `sql/analysis_queries.sql` if
  you've loaded the data into SQL Server / Postgres).
- In Power Query, set types: `OrderDate` → Date, `Revenue`/`Cost`/`Profit`/`UnitPrice` → Decimal,
  `Quantity` → Whole Number, `DiscountPct` → Percentage.

## 2. Data model
Single flat fact table (`sales_transactions`) is enough for this dashboard. If you want a
star schema instead, split out `Dim_Region`, `Dim_Product`, `Dim_Date` and relate them to
the fact table on `Region`, `Product`, and `OrderDate`.

## 3. DAX measures
Create these as new measures on the table:

```DAX
Total Revenue = SUM(sales_transactions[Revenue])

Total Profit = SUM(sales_transactions[Profit])

Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)

Total Orders = DISTINCTCOUNT(sales_transactions[OrderID])

Avg Order Value = DIVIDE([Total Revenue], [Total Orders], 0)

Revenue MoM % =
VAR CurrMonth = [Total Revenue]
VAR PrevMonth =
    CALCULATE([Total Revenue], DATEADD(sales_transactions[OrderDate], -1, MONTH))
RETURN DIVIDE(CurrMonth - PrevMonth, PrevMonth, 0)

Revenue YTD = TOTALYTD([Total Revenue], sales_transactions[OrderDate])
```

## 4. Suggested report layout (matches the Excel/Python dashboard)
- **KPI cards** (top row): Total Revenue, Total Profit, Profit Margin %, Total Orders, Avg Order Value
- **Line chart**: `Total Revenue` and `Total Profit` by `OrderDate` (month granularity)
- **Bar chart**: `Total Revenue` by `Region`
- **Horizontal bar**: `Total Profit` by `Product` (Top N filter = 10)
- **Stacked bar / matrix**: `Total Revenue` by `Region` × `Category`
- **Table**: Sales rep leaderboard — `SalesRep`, `Total Revenue`, `Total Profit`, `Total Orders`
- **Slicers**: `Region`, `Category`, `OrderDate` (date range)

## 5. Publish
File → Publish → Power BI Service, then pin key visuals to a dashboard for the
"faster decisions" interactive view referenced in the project summary.
