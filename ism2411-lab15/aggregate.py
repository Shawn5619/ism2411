# Aggregate & Chart — Capstone Warm-up
# name: Shawn Tran  ISM2411 Markum Reed
# runs w python aggregate.py

#Reflections
# 1,the titles and labels make it clear what each chart is showing.
# i could make the titles more specific if someone still wasnt sure.
#
# 2,south made $575,322.98 in revenue.
#december made $198,798.23 and was 31.2% above average.
#the median order was $143.00 and the mean was $388.99.
#
# 3,the monthly chart was a little confusing at first because i had to
# make sure all 12 months showed up. the capstone will use the same
# steps with grouping data and making charts.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

# load the data
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# make the money show as dollars
money = FuncFormatter(lambda x, pos: f"${x:,.0f}")


# exercise 1
# revenue by region

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(data=region_revenue, x="region", y="revenue",
            hue="region", palette="viridis", legend=False)
plt.title("Revenue by Region")
plt.xlabel("region")
plt.ylabel("revenue ($)")
plt.gca().yaxis.set_major_formatter(money)
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# south had the most revenue with $575,322.98


# exercise 2
# monthly revenue

df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum()
monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue")
plt.xlabel("month")
plt.ylabel("revenue ($)")
plt.gca().yaxis.set_major_formatter(money)
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak = monthly.idxmax()
average = monthly.mean()
above_average = (monthly.max() - average) / average * 100

# december was the highest month and was 31.2% above average


# exercise 3
# order size distribution

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("order revenue ($)")
plt.ylabel("number of orders")
plt.gca().xaxis.set_major_formatter(money)
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print("median order:", round(median_order, 2))
print("mean order:", round(mean_order, 2))

# it is right face because a few big orders pull the mean up
# the median is better for showing what a normal order looks like


# exercise 4
# revenue by product category

category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values(ascending=False)

# a bar chart works here because it lets us compare each category

plt.figure(figsize=(10, 5))
plt.bar(category_revenue.index, category_revenue.values)
plt.title("Revenue by Product Category")
plt.xlabel("product category")
plt.ylabel("revenue ($)")
plt.gca().yaxis.set_major_formatter(money)
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# electronics had the most revenue with $587,680.48


# exercise 5
# q1 uses seaborn instead of matplotlib
# seaborn makes it easier to add colors and gives the chart a cleaner look


# exercise 6
# total revenue and order count by region

region_totals = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_totals["average_order"] = (
    region_totals["total_revenue"] / region_totals["order_count"]
)

print(region_totals)

# south had the most orders with 1457
# north had the highest average order value at $423.03


# exercise 7

