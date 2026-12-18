from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "raw" / "superstore_demo_synthetic.csv"
OUTPUT = ROOT / "data" / "processed"
OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)
df.columns = df.columns.str.strip()
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()

for col in ["Order Date", "Ship Date"]:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df = df.drop_duplicates()
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)
df.to_csv(OUTPUT / "superstore_cleaned.csv", index=False)

summary = {
    "rows": len(df),
    "total_sales": round(df["Sales"].sum(), 2),
    "total_profit": round(df["Profit"].sum(), 2),
    "distinct_orders": int(df["Order ID"].nunique()),
    "unique_customers": int(df["Customer ID"].nunique()),
    "profit_margin": round(df["Profit"].sum() / df["Sales"].sum(), 4),
}
pd.Series(summary, name="value").to_csv(OUTPUT / "kpi_summary.csv")
for dimension in ["Category", "Region", "Segment"]:
    df.groupby(dimension, as_index=False).agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    ).to_csv(OUTPUT / f"performance_by_{dimension.lower().replace(' ', '_')}.csv", index=False)

print("Analysis complete. KPIs:", summary)
