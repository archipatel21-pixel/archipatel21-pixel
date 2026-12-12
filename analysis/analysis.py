import pandas as pd
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = pd.read_csv(HERE / "retail-sales-raw_original.csv")
df = raw.copy()
df["date_parsed"] = pd.to_datetime(df["date"], errors="coerce")
df["region"] = df["region"].astype("string").str.strip().str.title()
df["category"] = df["category"].astype("string").str.strip().str.title()
df = df.drop_duplicates(keep="first")
bad = (
    df["date_parsed"].isna()
    | df["unit_price"].isna()
    | (df["quantity"] <= 0)
    | (df["unit_price"] < 0)
    | (df["unit_cost"] < 0)
    | (~df["returned"].isin([0, 1]))
    | df[["order_id", "region", "category"]].isna().any(axis=1)
)
clean = df.loc[~bad].copy()
clean["month"] = clean["date_parsed"].dt.to_period("M").astype(str)
clean["net_sales_row"] = np.where(clean["returned"].eq(0), clean["quantity"] * clean["unit_price"], 0.0)
clean["cost_row"] = np.where(clean["returned"].eq(0), clean["quantity"] * clean["unit_cost"], 0.0)
clean["gross_profit_row"] = clean["net_sales_row"] - clean["cost_row"]
clean.drop(columns=["date_parsed"]).to_csv(HERE / "retail-sales-cleaned_reproduced.csv", index=False)

def summary(keys):
    g = clean.groupby(keys).agg(
        valid_transactions=("order_id", "size"),
        returned_transactions=("returned", "sum"),
        net_sales=("net_sales_row", "sum"),
        cost=("cost_row", "sum"),
        gross_profit=("gross_profit_row", "sum")
    ).reset_index()
    g["gross_margin_pct"] = np.where(g.net_sales != 0, g.gross_profit / g.net_sales, np.nan)
    g["return_rate"] = g.returned_transactions / g.valid_transactions
    return g

summary(["month"]).to_csv(HERE / "monthly_summary_reproduced.csv", index=False)
summary(["category"]).to_csv(HERE / "category_summary_reproduced.csv", index=False)
summary(["region"]).to_csv(HERE / "region_summary_reproduced.csv", index=False)
print(f"Valid rows: {len(clean)}")
print(f"Net sales: {clean.net_sales_row.sum():.2f}")
print(f"Gross profit: {clean.gross_profit_row.sum():.2f}")
