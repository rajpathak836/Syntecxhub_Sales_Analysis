
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# ---------------- KPIs ----------------
total_revenue = df['Revenue'].sum()
avg_order_value = df['Revenue'].mean()
top_region = df.groupby('Region')['Revenue'].sum().idxmax()
top_product = df.groupby('Product')['Revenue'].sum().idxmax()

print("===== KEY PERFORMANCE INDICATORS =====")
print("Total Revenue:", total_revenue)
print("Average Order Value:", avg_order_value)
print("Top Region:", top_region)
print("Top Product:", top_product)

# ---------------- Monthly Trend ----------------
df['Month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Revenue'].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.show()

# ---------------- Top Products ----------------
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False)

plt.figure()
top_products.plot(kind='bar')
plt.title("Top Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# ---------------- Region Revenue ----------------
region_sales = df.groupby('Region')['Revenue'].sum()

plt.figure()
region_sales.plot(kind='bar')
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("region_sales.png")
plt.show()

# ---------------- One Page Summary (TXT File Instead of PDF) ----------------
with open("Sales_Summary_Report.txt", "w") as f:
    f.write("SALES ANALYSIS SUMMARY REPORT\n")
    f.write("==============================\n\n")
    f.write(f"Total Revenue: {total_revenue}\n")
    f.write(f"Average Order Value: {avg_order_value}\n")
    f.write(f"Top Region: {top_region}\n")
    f.write(f"Top Product: {top_product}\n\n")
    f.write("Business Insights:\n")
    f.write("1. Focus marketing efforts on top-performing region.\n")
    f.write("2. Increase stock for top-selling product.\n")
    f.write("3. Analyze low-performing months for improvement.\n")

print("Project executed successfully. Charts and summary file generated.")
