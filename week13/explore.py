
"""
ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer
Name: Shawn

Self-Assessment

1. A boolean filter checks each row and only keeps the rows
that match a condition.

2. df["revenue"] selects one column as a Series.
df[["revenue"]] selects one column as a DataFrame.

3. Pandas makes it easier to organize, filter, and analyze
large amounts of data without doing everything manually.
"""

import pandas as pd

SALES_FILE = "data/retail_sales.csv"
OUTPUT_FILE = "data/explored.csv"

print("---Exercise 1---")

df = pd.read_csv(SALES_FILE)

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("---Exercise 2---")

south = df[df["region"] == "South"]

print(len(south))
print(south.head())


print("---Exercise 3---")

top_5 = df.sort_values("revenue", ascending=False).head(5)

print(top_5)

print("---Exercise 4---")

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print(len(big_south))
print(big_south.head())

print("---Exercise 5---")

df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())
print(df["per_unit"].mean())

print("---Exercise 6---")

print(df["region"].unique())
print(df["region"].value_counts())

print("---Exercise 7---")

selected = df[["region", "product", "revenue"]]

print(selected.shape)

print("---Exercise 8---")

df.to_csv(OUTPUT_FILE, index=False)

print("File saved successfully")
