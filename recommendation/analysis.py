import pandas as pd
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent
raw = pd.read_csv(BASE / "original_retail_sales_raw.csv")

def validate_input(data):
    if data is None or data.empty:
        raise ValueError("input dataset is empty")
    if "unit_cost" in data and (pd.to_numeric(data["unit_cost"], errors="coerce") < 0).any():
        raise ValueError("unit_cost must be non-negative")
    return True

validate_input(raw)
clean = raw.drop_duplicates().copy()
clean["category"] = clean["category"].astype(str).str.strip().str.title()
clean["region"] = clean["region"].astype(str).str.strip().str.title()
clean["date_parsed"] = pd.to_datetime(clean["date"], errors="coerce")
clean["revenue"] = clean["quantity"] * clean["unit_price"]
clean["cost"] = clean["quantity"] * clean["unit_cost"]
clean["gross_profit"] = clean["revenue"] - clean["cost"]
clean["gross_margin_pct"] = clean["gross_profit"] / clean["revenue"] * 100
clean.drop(columns=["date_parsed"]).to_csv(BASE / "cleaned_retail_sales.csv", index=False)
financial = clean[clean["unit_price"].notna()].copy()
print("Unique rows:", len(clean))
print("Financial KPI rows:", len(financial))
print("Revenue:", round(financial["revenue"].sum(), 2))
print("Gross profit:", round(financial["gross_profit"].sum(), 2))
