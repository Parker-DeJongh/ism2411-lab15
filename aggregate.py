#Self Assesment Questions
#1.) I think that they would be able to see and understand the findings in the charts.
# They are easy to read due to the labels and simplicity of each graph and chart.
#
# 2.) Exercise 1: The South generated the most revenue at $605,454.95,
# which is approximately 28.61% above the regional average
# of $470,758.98. 
# Exercise 2: December generated the most revenue at $199,684.11,
# which is approximately 26.48% above the monthly average
# of $157,883.43. 
# Exercise 3: The mean order size was $409.32, while the median was
# $144.99. The mean was approximately 2.82 times the median.
# This shows that large orders have a significant impact
# on the mean, making the median a better representation
# of a typical order.

#3.) Organizing, grouping, and cleaning the data was the most challenging part of this project.

#Ai disclosure: I had ChatGPT help me understand how to group some of the data.
# It also helped me with finding some of the percentages and explaining what the graphs mean.

print("--- Exercise 1 ---")
# Which region generates the most revenue?

import pandas as pd

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

by_region = (df.groupby("region")["revenue"].sum().reset_index()
             .sort_values("revenue", ascending=False))

print(by_region)

import matplotlib.pyplot as plt
plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color= "#CFC493")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# The South generates the most revenue at $605,454.95.

print("--- Exercise 2 ---")

# Which month generates the most revenue?

df["month"] = df["order_date"].dt.month

print(df["month"])

monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker= "o", linewidth = 2, color="#CFC493")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")   
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print(monthly)

# December generated the most revenue at $199,684.11,
# which is around 26% above the average monthly revenue
# of $157,883.43.

print("--- Exercise 3 ---")

# What is the distribution of order revenue?

plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="#CFC493", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Mean order size:", df["revenue"].mean())
print("Median order size:", df["revenue"].median())

# The distribution is right-skewed because the mean order
# size of $409.32 is much larger and farther down the graph than the median of $144.99.
# The median is a better representation of a typical order
# because the mean is affected by the outliers of the large orders.

print("--- Exercise 4 ---")

# Which product category generates the most revenue?

by_category = (df.groupby("product_category")["revenue"].sum().reset_index()
               .sort_values("revenue", ascending=False))

print(by_category)

plt.figure(figsize=(10,5))
plt.barh(by_category["product_category"], by_category["revenue"], color="#CFC493")
plt.gca().invert_yaxis()
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# Electronics generates the most revenue at $622,376.87,
# and Furniture came in second at $404,981.45.
# I chose a horizontal bar chart because it makes an easy illustration
# to compare revenue across the different product categories.

print("--- Exercise 5 ---")

import seaborn as sns

plt.figure(figsize=(10,5))
sns.histplot(data=df, x="revenue", bins=20, color="#CFC493")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# Seaborn creates a similar histogram,
# but the bars have slightly different styling.
# I think Seaborn makes creating statistical charts easier.

print("--- Exercise 6 ---")

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

# The South has the most orders with 1,465 orders.
# The North has the highest average order value
# at $454.00.
