"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 5
Question Number: 5.1
Title: End-to-End Sales Data Cleaning & Aggregation (Pandas)
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent


def build_raw_data():
    """Create a raw sales DataFrame with missing values and duplicates."""
    # Fixed (deterministic) data - 17 rows, including 2 exact duplicates.
    # np.nan marks the intentional missing values.
    data = {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                     111, 112, 113, 114, 115, 102, 107],
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones",
                    "Laptop", "Mouse", "Tablet", "Keyboard", "Monitor",
                    "Headphones", "Tablet", "Laptop", "Mouse", "Monitor",
                    "Mouse", "Mouse"],
        "Category": ["Electronics", "Accessories", "Accessories", "Electronics",
                     "Accessories", "Electronics", "Accessories", "Electronics",
                     "Accessories", np.nan, "Accessories", "Electronics",
                     "Electronics", "Accessories", "Electronics",
                     "Accessories", "Accessories"],
        "Date": ["2026-01-03", "2026-01-04", "2026-01-05", "2026-01-06",
                 "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
                 "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14",
                 "2026-01-15", "2026-01-16", "2026-01-17",
                 "2026-01-04", "2026-01-09"],
        "Region": ["North", "South", "East", "West", "North",
                   "South", np.nan, "West", "East", "North",
                   "South", "East", "West", "North", "South",
                   "South", np.nan],
        "Units_Sold": [2, 10, 6, 3, 8, 1, 12, 4, np.nan, 4,
                       7, 3, 2, 9, 4, 10, 12],
        "Unit_Price": [55000, 800, 1500, 12000, 2500, 55000, 800, 18000,
                       1500, 12000, np.nan, 18000, 55000, 800, 12000,
                       800, 800],
    }
    df = pd.DataFrame(data)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def clean_data(df):
    """Remove duplicates and fill missing values with median / mode."""
    print("\n--- Cleaning steps ---")
    print(f"Rows before cleaning: {len(df)}")

    # 1) Remove duplicate rows (keeps the first copy).
    df = df.drop_duplicates()
    print(f"Rows after removing duplicates: {len(df)}")

    # 2) Missing numeric values -> median of that column.
    for col in ["Units_Sold", "Unit_Price"]:
        median_value = df[col].median()
        missing = df[col].isna().sum()
        if missing:
            print(f"{col}: filling {missing} missing value(s) with median = {median_value}")
        df[col] = df[col].fillna(median_value)

    # 3) Missing text values -> mode (most common value) of that column.
    for col in ["Category", "Region", "Product"]:
        mode_value = df[col].mode()[0]
        missing = df[col].isna().sum()
        if missing:
            print(f"{col}: filling {missing} missing value(s) with mode = {mode_value}")
        df[col] = df[col].fillna(mode_value)

    # Units are whole numbers after imputation.
    df["Units_Sold"] = df["Units_Sold"].astype(int)
    return df.reset_index(drop=True)


def main():
    pd.set_option("display.width", 120)
    pd.set_option("display.max_columns", None)

    raw = build_raw_data()
    print("=== Q5.1 Sales Data Cleaning & Aggregation ===")
    print("\nRaw sales data (with NaN values and 2 duplicate rows):")
    print(raw.to_string(index=False))
    print("\nMissing values per column (raw):")
    print(raw.isna().sum().to_string())
    print(f"\nDuplicate rows in raw data: {raw.duplicated().sum()}")

    # Save the raw file so the starting point can be checked.
    raw_path = BASE_DIR / "sales_data.csv"
    raw.to_csv(raw_path, index=False)
    print(f"\nSaved raw data to: {raw_path.name}")

    df = clean_data(raw.copy())

    # Total_Sales using Series arithmetic. Pandas aligns the two Series
    # by their index, so each row's Units_Sold meets its own Unit_Price.
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCleaned sales data (with Total_Sales):")
    print(df.to_string(index=False))
    print(f"\nMissing values after cleaning: {df.isna().sum().sum()}")

    cleaned_path = BASE_DIR / "cleaned_sales.csv"
    df.to_csv(cleaned_path, index=False)
    print(f"\nSaved cleaned data to: {cleaned_path.name}")

    # ---- Filtering with loc (labels / conditions) and iloc (positions) ----
    print("\n--- Filtering examples ---")
    print("\nloc: North region orders (Order_ID, Product, Total_Sales):")
    print(df.loc[df["Region"] == "North",
                 ["Order_ID", "Product", "Total_Sales"]].to_string(index=False))

    print("\nloc: high-value orders where Total_Sales > 50000:")
    print(df.loc[df["Total_Sales"] > 50000].to_string(index=False))

    print("\niloc: first 3 rows, first 4 columns (by position):")
    print(df.iloc[0:3, 0:4].to_string(index=False))

    print("\niloc: last row (by position):")
    print(df.iloc[-1].to_string())

    # ---- Grouped summaries: groupby + agg (sum, mean, count) ----
    print("\n--- Grouped summary by Region ---")
    by_region = df.groupby("Region").agg(
        Total_Sales_Sum=("Total_Sales", "sum"),
        Total_Sales_Mean=("Total_Sales", "mean"),
        Order_Count=("Order_ID", "count"),
        Units_Sold_Sum=("Units_Sold", "sum"),
    ).round(2)
    print(by_region.to_string())

    print("\n--- Grouped summary by Category ---")
    by_category = df.groupby("Category").agg(
        Total_Sales_Sum=("Total_Sales", "sum"),
        Total_Sales_Mean=("Total_Sales", "mean"),
        Order_Count=("Order_ID", "count"),
        Units_Sold_Sum=("Units_Sold", "sum"),
    ).round(2)
    print(by_category.to_string())

    print("\n--- Grouped summary by Region and Category ---")
    by_both = df.groupby(["Region", "Category"]).agg(
        Total_Sales_Sum=("Total_Sales", "sum"),
        Total_Sales_Mean=("Total_Sales", "mean"),
        Order_Count=("Order_ID", "count"),
    ).round(2)
    print(by_both.to_string())

    # ---- Overall statistics ----
    print("\n--- describe() of numeric columns ---")
    print(df.describe().round(2).to_string())

    print(f"\nGrand total sales: {df['Total_Sales'].sum():,.2f}")
    print(f"Average order value: {df['Total_Sales'].mean():,.2f}")
    print("\nDone.")


if __name__ == "__main__":
    # Normal run and --demo both run the same demonstration.
    if "--demo" in sys.argv:
        print("[demo mode]")
    main()
