"""
Cross-check your Excel dashboard numbers against pandas.

Usage:
    python python/validate_kpis.py "data/Sample - Superstore.csv"
    python python/validate_kpis.py data/Superstore.xlsx
    python python/validate_kpis.py data/file.csv --dayfirst      # if your dates are dd/mm/yyyy

If a number in Excel does not match the number printed here, find out why before you publish.
"""
import argparse
import re
import sys

import pandas as pd

NEEDED = {
    "orderid": "order_id", "orderdate": "order_date", "shipdate": "ship_date",
    "shipmode": "ship_mode", "customerid": "customer_id", "segment": "segment",
    "state": "state", "region": "region", "category": "category",
    "subcategory": "sub_category", "sales": "sales", "quantity": "quantity",
    "discount": "discount", "profit": "profit",
}


def load(path):
    if path.lower().endswith((".xlsx", ".xls")):
        return pd.read_excel(path)
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            return pd.read_csv(path, encoding=enc)
        except UnicodeDecodeError:
            continue
    sys.exit("Could not read the file. Check the path and that it is a CSV or Excel file.")


def tidy(df, dayfirst):
    rename = {}
    for col in df.columns:
        key = re.sub(r"[^a-z0-9]", "", str(col).lower())
        if key in NEEDED:
            rename[col] = NEEDED[key]
    df = df.rename(columns=rename)
    missing = [v for v in NEEDED.values() if v not in df.columns]
    if missing:
        sys.exit(f"Missing columns: {missing}\nColumns found: {list(df.columns)}")
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce", dayfirst=dayfirst)
    df["ship_date"] = pd.to_datetime(df["ship_date"], errors="coerce", dayfirst=dayfirst)
    df["ship_days"] = (df["ship_date"] - df["order_date"]).dt.days
    df["year"] = df["order_date"].dt.year

    def band(d):
        if d == 0:
            return "1. No discount"
        if d <= 0.2:
            return "2. Low (up to 20%)"
        if d <= 0.4:
            return "3. Medium (21-40%)"
        return "4. High (over 40%)"

    df["discount_band"] = df["discount"].apply(band)
    return df


def summarize(df, by, n=None):
    g = df.groupby(by).agg(sales=("sales", "sum"), profit=("profit", "sum"),
                           orders=("order_id", "nunique"))
    g["margin_pct"] = 100 * g["profit"] / g["sales"]
    g = g.round(2).sort_values("sales", ascending=False)
    return g.head(n) if n else g


def main():
    p = argparse.ArgumentParser()
    p.add_argument("path")
    p.add_argument("--dayfirst", action="store_true")
    a = p.parse_args()

    df = tidy(load(a.path), a.dayfirst)
    print(f"Rows: {len(df):,} | bad order dates: {int(df['order_date'].isna().sum())} "
          f"| duplicate rows: {int(df.duplicated().sum())}\n")

    print("=== HEADLINE KPIs ===")
    print(f"Total sales    : {df['sales'].sum():,.2f}")
    print(f"Total profit   : {df['profit'].sum():,.2f}")
    print(f"Profit margin  : {100 * df['profit'].sum() / df['sales'].sum():.2f}%")
    print(f"Total quantity : {int(df['quantity'].sum()):,}")
    print(f"Orders         : {df['order_id'].nunique():,}")
    print(f"Customers      : {df['customer_id'].nunique():,}")
    print(f"Avg order value: {df['sales'].sum() / df['order_id'].nunique():,.2f}")

    print("\n=== BY YEAR ===")
    print(summarize(df, "year").sort_index().to_string())
    print("\n=== BY CATEGORY ===")
    print(summarize(df, "category").to_string())
    print("\n=== BY SUB-CATEGORY (sorted by profit, worst first) ===")
    print(summarize(df, ["category", "sub_category"]).sort_values("profit").to_string())
    print("\n=== BY REGION ===")
    print(summarize(df, "region").to_string())
    print("\n=== BY SEGMENT ===")
    print(summarize(df, "segment").to_string())
    print("\n=== TOP 10 STATES BY SALES ===")
    print(summarize(df, "state", 10).to_string())
    print("\n=== DISCOUNT BAND vs PROFIT ===")
    print(summarize(df, "discount_band").sort_index().to_string())
    print("\n=== AVERAGE SHIP DAYS BY SHIP MODE ===")
    print(df.groupby("ship_mode")["ship_days"].mean().round(2).sort_values().to_string())


if __name__ == "__main__":
    main()
