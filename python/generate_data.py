"""
Generates a synthetic regional sales dataset for the Sales Data Analysis
Dashboard project. Produces data/sales_data.csv with two years of daily
transaction-level records across regions, products, and sales reps.

Run:
    python python/generate_data.py
"""
import numpy as np
import pandas as pd
from datetime import date, timedelta

np.random.seed(42)

REGIONS = {
    "North":  {"reps": ["Alice Chen", "Ravi Patel"], "seasonality": 1.00},
    "South":  {"reps": ["Maria Gomez", "James Lee"], "seasonality": 1.10},
    "East":   {"reps": ["Wei Zhang", "Fatima Noor"], "seasonality": 0.95},
    "West":   {"reps": ["Diego Torres", "Emma Wilson"], "seasonality": 1.05},
}

PRODUCTS = [
    {"name": "ProLine Laptop",      "category": "Electronics", "unit_price": 950, "unit_cost": 700},
    {"name": "SmartHub Router",     "category": "Electronics", "unit_price": 120, "unit_cost": 70},
    {"name": "ErgoDesk Chair",      "category": "Furniture",   "unit_price": 260, "unit_cost": 150},
    {"name": "StandUp Desk",        "category": "Furniture",   "unit_price": 410, "unit_cost": 240},
    {"name": "ClearView Monitor",   "category": "Electronics", "unit_price": 300, "unit_cost": 190},
    {"name": "ComfortLine Sofa",    "category": "Furniture",   "unit_price": 780, "unit_cost": 480},
    {"name": "QuickCharge Cable",   "category": "Accessories", "unit_price": 18,  "unit_cost": 6},
    {"name": "TravelPro Backpack",  "category": "Accessories", "unit_price": 65,  "unit_cost": 28},
]

start_date = date(2024, 1, 1)
end_date = date(2025, 12, 31)
n_days = (end_date - start_date).days + 1

rows = []
order_id = 100000

for d in range(n_days):
    current_date = start_date + timedelta(days=d)
    month = current_date.month
    # simple seasonality bump around Nov-Dec (holiday) and July (summer promo)
    month_factor = 1.35 if month in (11, 12) else (1.15 if month == 7 else 1.0)
    weekday_factor = 0.55 if current_date.weekday() >= 5 else 1.0  # slower weekends

    for region, rinfo in REGIONS.items():
        base_orders = np.random.poisson(lam=3.2 * rinfo["seasonality"] * month_factor * weekday_factor)
        for _ in range(base_orders):
            product = PRODUCTS[np.random.randint(len(PRODUCTS))]
            qty = max(1, int(np.random.gamma(shape=2.0, scale=1.5)))
            discount_pct = np.random.choice([0, 0, 0, 0.05, 0.10, 0.15], p=[0.55, 0.1, 0.1, 0.1, 0.1, 0.05])
            unit_price = product["unit_price"]
            unit_cost = product["unit_cost"]
            revenue = round(qty * unit_price * (1 - discount_pct), 2)
            cost = round(qty * unit_cost, 2)
            profit = round(revenue - cost, 2)
            rep = rinfo["reps"][np.random.randint(len(rinfo["reps"]))]

            order_id += 1
            rows.append({
                "OrderID": order_id,
                "OrderDate": current_date.isoformat(),
                "Region": region,
                "SalesRep": rep,
                "Product": product["name"],
                "Category": product["category"],
                "Quantity": qty,
                "UnitPrice": unit_price,
                "DiscountPct": discount_pct,
                "Revenue": revenue,
                "Cost": cost,
                "Profit": profit,
            })

df = pd.DataFrame(rows).sort_values(["OrderDate", "OrderID"]).reset_index(drop=True)
df.to_csv("data/sales_data.csv", index=False)
print(f"Generated {len(df):,} rows -> data/sales_data.csv")
print(f"Date range: {df['OrderDate'].min()} to {df['OrderDate'].max()}")
print(f"Total revenue: ${df['Revenue'].sum():,.0f}")
print(f"Total profit:  ${df['Profit'].sum():,.0f}")
