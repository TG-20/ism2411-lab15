# ISM2411 Lab 15 - Aggregate & Chart - Capstone Warm-up
# Author: Toghrul Guliyev
# Run from the ism2411-lab15 folder:  python aggregate.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])


# ============================================================
# Q1: Which region brings in the most revenue?
# ============================================================
region_rev = (df.groupby("region")["revenue"].sum()
                .reset_index()
                .sort_values("revenue", ascending=False))

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = region_rev.iloc[0]
avg_region = region_rev["revenue"].mean()
print(f"Q1: {top['region']} is the top region with ${top['revenue']:,.2f} in revenue, "
      f"{(top['revenue'] / avg_region - 1) * 100:.1f}% above the regional average.")


# ============================================================
# Q2: How does revenue change month to month?
# ============================================================
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly.values, marker="o", color="darkorange")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13), ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly.idxmax()
pct_above = (monthly.max() / monthly.mean() - 1) * 100
print(f"Q2: Month {peak_month} is the peak with ${monthly.max():,.2f}, "
      f"{pct_above:.1f}% above the monthly average.")


# ============================================================
# Q3: What does a typical order look like? (Seaborn version - Exercise 5)
# ============================================================
# Exercise 5: replaced plt.hist with sns.histplot. Difference: Seaborn adds
# nicer default styling and can overlay a KDE curve with one argument
# (kde=True), which takes extra code in plain matplotlib.
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="seagreen")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Q3: Median order = ${median_order:,.2f}, mean order = ${mean_order:,.2f}")
if mean_order > median_order * 1.05:
    shape = "right-skewed, so the median is the better 'typical order' number because a few big orders pull the mean up"
elif mean_order < median_order * 0.95:
    shape = "left-skewed, so the median is the better 'typical order' number because a few small orders pull the mean down"
else:
    shape = "approximately symmetric, so the mean and median both describe a typical order well"
print(f"Q3: The distribution is {shape}.")


# ============================================================
# Q4 (custom): Which day of the week brings in the most revenue?
# A manager could use this to plan staffing and promotions.
# Chart choice: a bar chart, because days are separate categories
# being compared, not a continuous trend.
# ============================================================
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
df["weekday"] = df["order_date"].dt.day_name()
weekday_rev = df.groupby("weekday")["revenue"].sum().reindex(days, fill_value=0)

plt.figure(figsize=(9, 5))
plt.bar(weekday_rev.index, weekday_rev.values, color="slateblue")
plt.title("Total Revenue by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print(f"Q4: {weekday_rev.idxmax()} brings in the most revenue (${weekday_rev.max():,.2f}).")


# ============================================================
# Exercise 6: Multiple aggregations with .agg()
# ============================================================
summary = df.groupby("region").agg(total_revenue=("revenue", "sum"),
                                   order_count=("revenue", "count"))
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print("\nExercise 6:")
print(summary)
print(f"Most orders: {summary['order_count'].idxmax()}")
print(f"Highest average order value: {summary['avg_order_value'].idxmax()}")
# Answer: South has the most orders (1,439), and North has the highest
# average order value (about $457 per order).

# ============================================================
# Self-Assessment
# ============================================================
# 1. Yes - each chart has a clear title and labeled axes, so someone new could
#    see the top region, the peak month, the order-size shape, and the best
#    weekday within 10 seconds. The bar charts work best; the histogram needs
#    the title to explain what "order size" means.
# 2. Findings with context: see the Q1-Q3 printed sentences above
#    (e.g., "Region X drove $Y in revenue, which is Z% above the average").
# 3. The hardest part was getting the dates parsed and making sure all 12
#    months show on the x-axis even if a month has no sales.
