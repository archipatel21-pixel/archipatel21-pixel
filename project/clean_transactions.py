import sys
import pandas as pd
import numpy as np

REQUIRED = ["order_id", "date", "region", "category", "quantity", "unit_price", "unit_cost", "returned"]

def clean_transactions(data):
    if data is None or len(data) == 0:
        raise ValueError("Input dataset is empty.")
    missing = [c for c in REQUIRED if c not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    work = data[REQUIRED].copy()
    work.insert(0, "source_row_number", np.arange(2, len(work) + 2))
    dup_mask = work[REQUIRED].duplicated(keep="first")
    duplicates = work.loc[dup_mask].copy()
    work = work.loc[~dup_mask].copy()
    parsed = pd.to_datetime(work["date"], format="%Y-%m-%d", errors="coerce")
    work["date"] = parsed.dt.strftime("%Y-%m-%d")
    work["category"] = work["category"].astype("string").str.strip().str.title()
    bad_date, bad_price = parsed.isna(), work["unit_price"].isna()
    bad = bad_date | bad_price
    quarantine = work.loc[bad].copy()
    quarantine["quarantine_reason"] = [
        "Invalid date; missing unit_price" if d and p else
        "Invalid date" if d else "Missing unit_price"
        for d, p in zip(bad_date.loc[bad], bad_price.loc[bad])
    ]
    accepted = work.loc[~bad].copy()
    accepted["net_sales"] = np.where(accepted["returned"].eq(0),
                                     accepted["quantity"] * accepted["unit_price"], 0.0).round(2)
    return (accepted[["source_row_number"] + REQUIRED + ["net_sales"]],
            quarantine[["source_row_number"] + REQUIRED + ["quarantine_reason"]],
            duplicates[["source_row_number"] + REQUIRED])

if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else "retail-sales-raw.csv"
    df = pd.read_csv(source, dtype={"order_id": "string", "date": "string"})
    clean, quarantine, duplicates = clean_transactions(df)
    clean.to_csv("retail-sales-clean.csv", index=False)
    quarantine.to_csv("retail-sales-quarantine.csv", index=False)
    duplicates.to_csv("retail-sales-exact-duplicates.csv", index=False)
    print(f"Input={len(df)}; accepted={len(clean)}; quarantined={len(quarantine)}; exact_duplicates={len(duplicates)}")
