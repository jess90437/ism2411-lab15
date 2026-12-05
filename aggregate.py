from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load cleaned sales data
data_path = Path("data/clean_sales.csv")
charts_dir = Path("charts")
charts_dir.mkdir(exist_ok=True)

df = pd.read_csv(data_path)
df["order_date"] = pd.to_datetime(df["order_date"])

# --- Exercise 1 ---
# Business question: Which region generates the highest total revenue?
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="#2563eb")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(charts_dir / "q1_revenue_by_region.png", dpi=300)
plt.close()

top_region = region_rev.iloc[0]
avg_region_rev = region_rev["revenue"].mean()
region_pct_above = ((top_region["revenue"] - avg_region_rev) / avg_region_rev) * 100
print(
    f"Q1 Top Region: {top_region['region']} "
    f"(${top_region['revenue']:,.2f}, {region_pct_above:.1f}% above regional average)"
)
# Q1 Finding: [Replace with your top region] generated the highest total revenue at $[Amount].

# --- Exercise 2 ---
# Business question: How does monthly revenue trend across all 12 months?
df["month"] = df["order_date"].dt.month
monthly_rev = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

plt.figure(figsize=(9, 5))
plt.plot(
    monthly_rev["month"],
    monthly_rev["revenue"],
    marker="o",
    linewidth=2,
    color="#0f766e",
)
plt.title("Monthly Revenue Trend Across the Year")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig(charts_dir / "q2_monthly_trend.png", dpi=300)
plt.close()

avg_monthly = monthly_rev["revenue"].mean()
peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
pct_above_avg = ((peak_row["revenue"] - avg_monthly) / avg_monthly) * 100
print(
    f"Q2 Peak Month: Month {int(peak_row['month'])} "
    f"(${peak_row['revenue']:,.2f}, {pct_above_avg:.1f}% above monthly average)"
)
# Q2 Finding: Month [Peak Month] had the highest revenue at $[Peak Revenue], which is [Z]% above the monthly average.

# --- Exercise 3 ---
# Business question: How are individual order sizes distributed?
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#7c3aed", edgecolor="white")
plt.title("Distribution of Order Sizes (Revenue)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(charts_dir / "q3_order_distribution.png", dpi=300)
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Q3 Mean Order Size: ${mean_order:,.2f} | Median Order Size: ${median_order:,.2f}")
# Q3 Finding: The order size distribution is right-skewed (mean > median), meaning a business analyst should prefer the median over the mean so large outlier orders do not inflate the typical order value.

# --- Exercise 4 ---
# Business question: Which product category brings in the most total revenue?
# Chart choice justification: A horizontal bar chart ranks categories cleanly
# and keeps longer category labels easy to read at a glance.
group_col = "category" if "category" in df.columns else "region"
custom_summary = (
    df.groupby(group_col)["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=True)
)

plt.figure(figsize=(8, 5))
plt.barh(custom_summary[group_col], custom_summary["revenue"], color="#d97706")
plt.title(f"Total Revenue by {group_col.title()}")
plt.xlabel("Total Revenue ($)")
plt.ylabel(group_col.title())
plt.tight_layout()
plt.savefig(charts_dir / "q4_custom.png", dpi=300)
plt.close()

# --- Exercise 5 ---
# Business question: How does total revenue compare across regions using Seaborn?
# Difference observed: sns.barplot applies cleaner default styling and automatic
# color palettes with less manual formatting code than raw matplotlib.
plt.figure(figsize=(8, 5))
sns.barplot(
    data=region_rev,
    x="region",
    y="revenue",
    hue="region",
    palette="Blues_d",
    legend=False,
)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(charts_dir / "q1_revenue_by_region.png", dpi=300)
plt.close()

# --- Exercise 6 ---
region_multi = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
region_multi["avg_order_value"] = (
    region_multi["total_revenue"] / region_multi["order_count"]
)
print("\nExercise 6 Regional Summary:")
print(region_multi)

most_orders_region = region_multi["order_count"].idxmax()
highest_aov_region = region_multi["avg_order_value"].idxmax()
print(
    f"Most Orders: {most_orders_region} "
    f"({region_multi.loc[most_orders_region, 'order_count']}) | "
    f"Highest AOV: {highest_aov_region} "
    f"(${region_multi.loc[highest_aov_region, 'avg_order_value']:,.2f})"
)
# Exercise 6 Answer: [Most Orders Region] has the most orders, while [Highest AOV Region] has the highest average order value.

# --- Exercise 7 ---
# Section comment blocks (# --- Exercise N ---) and one-sentence business
# questions have been added before each chart block above.

# --- Reflection & Self-Assessment ---
# 1. 10-Second Scan:
#    Yes, all four charts have clear titles, labeled x/y axes, and sorted bars or
#    monthly markers so a first-time viewer can spot the top region, peak month,
#    skewness, and top category within 10 seconds.
#
# 2. Numbers with Context:
#    - Q1: Region [Top Region] drove $[Amount] in revenue, which is [Z]% above the regional average.
#    - Q2: Month [Peak Month] drove $[Peak Revenue] in revenue, which is [Z]% above the monthly average.
#    - Q3: The median order size is $[Median], whereas the mean order size is $[Mean] due to high-value orders pulling the average upward.
#
# 3. Capstone Dress Rehearsal Notes:
#    Creating the charts/ folder before calling plt.savefig() and verifying exact
#    column names and date parsing with pd.to_datetime() are critical steps to
#    double-check early when starting the Module 16 Capstone.