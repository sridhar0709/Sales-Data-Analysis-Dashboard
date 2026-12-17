"""Reconcile dashboard inputs independently of the plotting code."""
import csv
from decimal import Decimal as D
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[1]
with (base/"data/sales_data.csv").open(encoding="utf-8-sig") as f:
    rows=list(csv.DictReader(f))
assert rows
groups=Counter()
for i,r in enumerate(rows,2):
    revenue=D(r["Revenue"])
    assert abs(revenue-D(r["Cost"])-D(r["Profit"]))<=D(".01"),i
    groups[r["Region"]]+=revenue
total=sum(groups.values())
assert total>0
print(len(set(r["OrderID"] for r in rows)),"distinct orders",total,"revenue")
for image in ["monthly_trend","revenue_by_region","margin_by_category","top_products"]:
    assert (base/"images"/(image+".png")).read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
