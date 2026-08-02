-- Sales Data Analysis Dashboard: KPI & reporting queries
-- These map directly to the visuals in Power BI / Excel.

-- 1. Headline KPIs: total revenue, profit, margin, orders
SELECT
    SUM(Revenue)                              AS TotalRevenue,
    SUM(Profit)                               AS TotalProfit,
    ROUND(SUM(Profit) / NULLIF(SUM(Revenue),0) * 100, 2) AS ProfitMarginPct,
    COUNT(DISTINCT OrderID)                   AS TotalOrders,
    ROUND(SUM(Revenue) / NULLIF(COUNT(DISTINCT OrderID),0), 2) AS AvgOrderValue
FROM sales_transactions;

-- 2. Revenue & profit by region (main regional BI table)
SELECT
    Region,
    SUM(Revenue)                              AS Revenue,
    SUM(Profit)                               AS Profit,
    ROUND(SUM(Profit) / NULLIF(SUM(Revenue),0) * 100, 2) AS MarginPct,
    COUNT(DISTINCT OrderID)                   AS Orders
FROM sales_transactions
GROUP BY Region
ORDER BY Revenue DESC;

-- 3. Monthly revenue trend (for line chart / time series visual)
SELECT
    DATE_TRUNC('month', OrderDate)::date      AS MonthStart,
    SUM(Revenue)                              AS Revenue,
    SUM(Profit)                               AS Profit
FROM sales_transactions
GROUP BY 1
ORDER BY 1;

-- 4. Top 10 products by profit
SELECT
    Product,
    Category,
    SUM(Quantity)                             AS UnitsSold,
    SUM(Revenue)                              AS Revenue,
    SUM(Profit)                               AS Profit
FROM sales_transactions
GROUP BY Product, Category
ORDER BY Profit DESC
LIMIT 10;

-- 5. Sales rep leaderboard
SELECT
    SalesRep,
    Region,
    SUM(Revenue)                              AS Revenue,
    SUM(Profit)                               AS Profit,
    COUNT(DISTINCT OrderID)                   AS Orders
FROM sales_transactions
GROUP BY SalesRep, Region
ORDER BY Revenue DESC;

-- 6. Category mix by region (for stacked bar / matrix visual)
SELECT
    Region,
    Category,
    SUM(Revenue)                              AS Revenue,
    SUM(Profit)                               AS Profit
FROM sales_transactions
GROUP BY Region, Category
ORDER BY Region, Revenue DESC;

-- 7. Month-over-month revenue growth (window function)
WITH monthly AS (
    SELECT DATE_TRUNC('month', OrderDate)::date AS MonthStart, SUM(Revenue) AS Revenue
    FROM sales_transactions
    GROUP BY 1
)
SELECT
    MonthStart,
    Revenue,
    LAG(Revenue) OVER (ORDER BY MonthStart)     AS PrevMonthRevenue,
    ROUND(
        (Revenue - LAG(Revenue) OVER (ORDER BY MonthStart))
        / NULLIF(LAG(Revenue) OVER (ORDER BY MonthStart),0) * 100, 2
    )                                            AS MoM_GrowthPct
FROM monthly
ORDER BY MonthStart;

-- 8. Discount impact: average discount vs margin by category
SELECT
    Category,
    ROUND(AVG(DiscountPct) * 100, 2)          AS AvgDiscountPct,
    ROUND(SUM(Profit) / NULLIF(SUM(Revenue),0) * 100, 2) AS MarginPct
FROM sales_transactions
GROUP BY Category
ORDER BY MarginPct DESC;
