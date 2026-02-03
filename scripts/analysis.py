import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# Load Data Safely
# -----------------------------
try:
    df = pd.read_csv("data/sales_data.csv")   # Ensure file exists in /data
    print("✅ Data loaded successfully!")
    print("📋 Columns in dataset:", df.columns.tolist())
except FileNotFoundError:
    print("❌ Error: sales_data.csv not found in the data folder.")
    exit()
except Exception as e:
    print("❌ Error loading CSV file:", e)
    exit()

# -----------------------------
# Convert Date Column
# -----------------------------
if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# -----------------------------
# Create Charts Folder
# -----------------------------
charts_path = "reports/charts"
if os.path.isfile(charts_path):
    os.remove(charts_path)   # remove file if it blocks folder creation
os.makedirs(charts_path, exist_ok=True)

# -----------------------------
# KPIs (using Sales)
# -----------------------------
total_sales = df["Sales"].sum()
top_product = df.groupby("Product Name")["Sales"].sum().idxmax()
top_category = df.groupby("Category")["Sales"].sum().idxmax()
top_region = df.groupby("Region")["Sales"].sum().idxmax()

print("📊 Total Sales:", total_sales)
print("🏆 Top-Selling Product:", top_product)
print("🎯 High-Value Category:", top_category)
print("🌍 Best Region:", top_region)

# -----------------------------
# KPIs (using Profit)
# -----------------------------
total_profit = df["Profit"].sum()
top_profit_product = df.groupby("Product Name")["Profit"].sum().idxmax()
top_profit_category = df.groupby("Category")["Profit"].sum().idxmax()
top_profit_region = df.groupby("Region")["Profit"].sum().idxmax()

print("💰 Total Profit:", total_profit)
print("💎 Most Profitable Product:", top_profit_product)
print("📂 Most Profitable Category:", top_profit_category)
print("🌍 Most Profitable Region:", top_profit_region)

# -----------------------------
# Monthly Sales Trend
# -----------------------------
monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()

monthly_sales.plot(kind="bar", figsize=(10, 5), title="Monthly Sales Trend")
plt.tight_layout()
plt.savefig(f"{charts_path}/monthly_sales.png")
plt.close()

# -----------------------------
# Top 5 Products by Sales
# -----------------------------
top_products = df.groupby("Product Name")["Sales"].sum().nlargest(5)

sns.barplot(x=top_products.index, y=top_products.values)
plt.title("Top 5 Products by Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{charts_path}/top_products.png")
plt.close()

# -----------------------------
# Sales by Region
# -----------------------------
region_sales = df.groupby("Region")["Sales"].sum()

region_sales.plot(kind="pie", autopct="%1.1f%%", figsize=(6, 6))
plt.title("Sales by Region")
plt.tight_layout()
plt.savefig(f"{charts_path}/region_sales.png")
plt.close()

# -----------------------------
# Top 5 Products by Profit
# -----------------------------
top_profit_products = df.groupby("Product Name")["Profit"].sum().nlargest(5)

sns.barplot(x=top_profit_products.index, y=top_profit_products.values)
plt.title("Top 5 Products by Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{charts_path}/top_profit_products.png")
plt.close()

# -----------------------------
# Profit by Region
# -----------------------------
region_profit = df.groupby("Region")["Profit"].sum()

region_profit.plot(kind="pie", autopct="%1.1f%%", figsize=(6, 6))
plt.title("Profit by Region")
plt.tight_layout()
plt.savefig(f"{charts_path}/region_profit.png")
plt.close()

print("✅ Charts saved in reports/charts/")
# -----------------------------
# Generate Summary Report
# -----------------------------
summary_path = "reports/summary.md"
with open(summary_path, "w", encoding="utf-8") as f:
    f.write("# Sales & Profit Analytics Report\n\n")
    f.write(f"📊 Total Sales: {total_sales}\n")
    f.write(f"💰 Total Profit: {total_profit}\n\n")
    f.write(f"🏆 Top-Selling Product: {top_product}\n")
    f.write(f"💎 Most Profitable Product: {top_profit_product}\n")
    f.write(f"🎯 High-Value Category: {top_category}\n")
    f.write(f"📂 Most Profitable Category: {top_profit_category}\n")
    f.write(f"🌍 Best Region (Sales): {top_region}\n")
    f.write(f"🌍 Most Profitable Region: {top_profit_region}\n\n")
    f.write("## Charts\n")
    f.write("- Monthly Sales Trend → reports/charts/monthly_sales.png\n")
    f.write("- Top Products by Sales → reports/charts/top_products.png\n")
    f.write("- Sales by Region → reports/charts/region_sales.png\n")
    f.write("- Top Products by Profit → reports/charts/top_profit_products.png\n")
    f.write("- Profit by Region → reports/charts/region_profit.png\n")

print("📄 Summary report generated at reports/summary.md")
