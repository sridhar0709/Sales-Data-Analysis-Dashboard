"""
Sales Data Analysis Dashboard - Python analysis layer.

Loads data/sales_data.csv, computes the core KPIs, and renders the chart
images used in the dashboard / README (images/*.png).

Run:
    python python/analysis.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

df = pd.read_csv("data/sales_data.csv", parse_dates=["OrderDate"])
df["Month"] = df["OrderDate"].values.astype("datetime64[M]")

# ---------- KPIs ----------
total_revenue = df["Revenue"].sum()
total_profit = df["Profit"].sum()
margin_pct = total_profit / total_revenue * 100
total_orders = df["OrderID"].nunique()
avg_order_value = total_revenue / total_orders

print("=== Headline KPIs ===")
print(f"Total Revenue:     ${total_revenue:,.0f}")
print(f"Total Profit:      ${total_profit:,.0f}")
print(f"Profit Margin:     {margin_pct:.1f}%")
print(f"Total Orders:      {total_orders:,}")
print(f"Avg Order Value:   ${avg_order_value:,.2f}")

region_summary = (
    df.groupby("Region")
      .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Orders=("OrderID", "nunique"))
      .assign(MarginPct=lambda x: (x["Profit"] / x["Revenue"] * 100).round(1))
      .sort_values("Revenue", ascending=False)
)
print("\n=== Revenue & Profit by Region ===")
print(region_summary)

monthly = df.groupby("Month").agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum")).reset_index()

top_products = (
    df.groupby(["Product", "Category"])
      .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Units=("Quantity", "sum"))
      .sort_values("Profit", ascending=False)
      .head(10)
)
print("\n=== Top 10 Products by Profit ===")
print(top_products)

# ---------- Charts ----------
plt.rcParams.update({"font.size": 10, "axes.titleweight": "bold"})

# 1. Monthly revenue & profit trend
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(monthly["Month"], monthly["Revenue"], marker="o", label="Revenue", color="#2563eb")
ax.plot(monthly["Month"], monthly["Profit"], marker="o", label="Profit", color="#16a34a")
ax.set_title("Monthly Revenue & Profit Trend")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.legend()
ax.grid(alpha=0.3)
fig.autofmt_xdate()
fig.tight_layout()
fig.savefig("images/monthly_trend.png", dpi=150)

# 2. Revenue by region
fig, ax = plt.subplots(figsize=(7, 4.5))
region_summary["Revenue"].plot(kind="bar", ax=ax, color="#2563eb")
ax.set_title("Revenue by Region")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.set_xlabel("")
plt.xticks(rotation=0)
fig.tight_layout()
fig.savefig("images/revenue_by_region.png", dpi=150)

# 3. Profit margin by category
cat_summary = df.groupby("Category").agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"))
cat_summary["MarginPct"] = cat_summary["Profit"] / cat_summary["Revenue"] * 100
fig, ax = plt.subplots(figsize=(7, 4.5))
cat_summary["MarginPct"].sort_values().plot(kind="barh", ax=ax, color="#16a34a")
ax.set_title("Profit Margin % by Category")
ax.set_xlabel("Margin %")
fig.tight_layout()
fig.savefig("images/margin_by_category.png", dpi=150)

# 4. Top 10 products by profit
fig, ax = plt.subplots(figsize=(8, 5))
top_products["Profit"].sort_values().plot(kind="barh", ax=ax, color="#7c3aed")
ax.set_title("Top 10 Products by Profit")
ax.set_xlabel("Profit ($)")
fig.tight_layout()
fig.savefig("images/top_products.png", dpi=150)

print("\nCharts saved to images/")
