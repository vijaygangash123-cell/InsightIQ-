import pandas as pd

# Load dataset
df = pd.read_excel("data/raw/superstore_sales.xlsx")

# Display first 5 rows
print(df.head())

# Dataset dimensions
print("Dataset Shape:", df.shape)
# Dataset information
df.info()

# 1. Check column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())


# 2. Check dataset size
print("\n--- DATASET SHAPE ---")
print(df.shape)


# 3. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())


# 4. Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())


# 5. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))

# Create a copy of original dataset
clean_df = df.copy()

print("Original dataset:", df.shape)
print("Working dataset:", clean_df.shape)

# Clean column names
clean_df.columns = (
    clean_df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print(clean_df.columns.tolist())

# Count duplicate rows
duplicates = clean_df.duplicated().sum()

print("Duplicate records:", duplicates)

clean_df = clean_df.drop_duplicates()

print("Shape after removing duplicates:", clean_df.shape)

# Count missing values
missing = clean_df.isnull().sum()

print("Missing values:")
print(missing[missing > 0])

# Check data types
print("\nColumn Data Types:")
print(clean_df.dtypes)

# Convert date columns into datetime format

clean_df['order_date'] = pd.to_datetime(
    clean_df['order_date'],
    errors='coerce'
)
clean_df['ship_date'] = pd.to_datetime(
    clean_df['ship_date'],
    errors='coerce'
)
print("\nUpdated Data Types:")
print(clean_df[['order_date', 'ship_date']].dtypes)

# Extract month and year
clean_df['order_month'] = clean_df['order_date'].dt.month
clean_df['order_year'] = clean_df['order_date'].dt.year

print("\nMonth and Year:")
print(clean_df[['order_date', 'order_month', 'order_year']].head(10))

# Extract day name
clean_df['order_day'] = clean_df['order_date'].dt.day_name()

print("\nOrder Day:")
print(clean_df[['order_date', 'order_day']].head(10))

# Feature Engineering

# Calculate delivery days
clean_df['delivery_days'] = (
    clean_df['ship_date'] - clean_df['order_date']
).dt.days

print("\nDelivery Days:")
print(clean_df[['order_date', 'ship_date', 'delivery_days']].head(10))

import matplotlib.pyplot as plt
import seaborn as sns

# Total Sales
total_sales = clean_df['sales'].sum()

print("\nTotal Sales:", total_sales)

# Total Profit
total_profit = clean_df['profit'].sum()

print("\nTotal Profit:", total_profit)

# Sales by Category
category_sales = clean_df.groupby('category')['sales'].sum()

print("\nSales by Category:")
print(category_sales)

# Sales by Region
region_sales = clean_df.groupby('region')['sales'].sum()

print("\nSales by Region:")
print(region_sales)

# Sales by Customer Segment
segment_sales = clean_df.groupby('segment')['sales'].sum()

print("\nSales by Segment:")
print(segment_sales)

# Sales by Category Visualization

category_sales = clean_df.groupby('category')['sales'].sum()

plt.figure(figsize=(8, 5))

category_sales.plot(kind='bar')

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

top_products = (
    clean_df.groupby('product_name')['sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(top_products)

top_customers = (
    clean_df.groupby('customer_name')['sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Customers by Sales:")
print(top_customers)

category_profit = clean_df.groupby('category')['profit'].sum()

print("\nProfit by Category:")
print(category_profit)

#profit by product catagory
plt.figure(figsize=(8, 5))

category_profit.plot(kind='bar')

plt.title("Profit by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

monthly_sales = (
    clean_df.groupby('order_month')['sales']
    .sum()
)

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure(figsize=(10, 5))

monthly_sales.plot(kind='line', marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()
plt.show()

yearly_sales = (
    clean_df.groupby('order_year')['sales']
    .sum()
)

print("\nYearly Sales:")
print(yearly_sales)

plt.figure(figsize=(8, 5))

yearly_sales.plot(kind='bar')

plt.title("Yearly Sales Analysis")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

#overall profit margin
total_sales = clean_df['sales'].sum()
total_profit = clean_df['profit'].sum()

profit_margin = (total_profit / total_sales) * 100

print("\nOverall Profit Margin:", round(profit_margin, 2), "%")

#top 10 profitable products
top_profit_products = (
    clean_df.groupby('product_name')['profit']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Profitable Products:")
print(top_profit_products)

#bottom 10 profitable products
bottom_profit_products = (
    clean_df.groupby('product_name')['profit']
    .sum()
    .sort_values(ascending=True)
    .head(10)
)

print("\nBottom 10 Products by Profit:")
print(bottom_profit_products)

#profit by region
region_profit = (
    clean_df.groupby('region')['profit']
    .sum()
    .sort_values(ascending=False)
)

print("\nProfit by Region:")
print(region_profit)

#visualization by region  profit
plt.figure(figsize=(10, 5))

region_profit.plot(kind='bar')

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#top 10 customers
customer_sales = (
    clean_df.groupby('customer_name')['sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nCustomer Sales:")
print(customer_sales.head(10))

#number of orders per customer
customer_orders = (
    clean_df.groupby('customer_name')['order_id']
    .nunique()
    .sort_values(ascending=False)
)

print("\nTop 10 Customers by Number of Orders:")
print(customer_orders.head(10))

#Customer sales visualization

plt.figure(figsize=(10, 5))

customer_sales.head(10).plot(kind='bar')

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#Sales by customer segment
segment_sales = (
    clean_df.groupby('segment')['sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Customer Segment:")
print(segment_sales)

#Visualize customer segments
plt.figure(figsize=(8, 5))

segment_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Sales Distribution by Customer Segment")
plt.ylabel("")

plt.tight_layout()
plt.show()

#sales by country
country_sales = (
    clean_df.groupby('country')['sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Countries by Sales:")
print(country_sales.head(10))

#sales by state
state_sales = (
    clean_df.groupby('state')['sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 States by Sales:")
print(state_sales.head(10))

#top 10 states with lowest profit
state_profit = (
    clean_df.groupby('state')['profit']
    .sum()
    .sort_values(ascending=True)
)

print("\n10 States with Lowest Profit:")
print(state_profit.head(10))

#visualization of top 10 countries
plt.figure(figsize=(10, 5))

country_sales.head(10).plot(kind='bar')

plt.title("Top 10 Countries by Sales")
plt.xlabel("Country")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#visualization of top 10 states
plt.figure(figsize=(12, 5))

state_sales.head(10).plot(kind='bar')

plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#Orders by shipping mode
shipping_orders = (
    clean_df.groupby('ship_mode')['order_id']
    .nunique()
    .sort_values(ascending=False)
)

print("\nOrders by Shipping Mode:")
print(shipping_orders)

#Average delivery time by shipping mode
avg_delivery = (
    clean_df.groupby('ship_mode')['delivery_days']
    .mean()
)

print("\nAverage Delivery Days by Shipping Mode:")
print(avg_delivery.round(2))

#Shipping mode sales
shipping_sales = (
    clean_df.groupby('ship_mode')['sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Shipping Mode:")
print(shipping_sales)

#Visualize average delivery time
plt.figure(figsize=(9, 5))

avg_delivery.plot(kind='bar')

plt.title("Average Delivery Time by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Average Delivery Days")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

#Visualize orders by shipping mode
plt.figure(figsize=(8, 5))

shipping_orders.plot(kind='pie', autopct='%1.1f%%')

plt.title("Order Distribution by Shipping Mode")
plt.ylabel("")

plt.tight_layout()
plt.show()

#Calculate correlation
correlation = clean_df[
    ['sales', 'profit', 'quantity', 'discount']
].corr()

print("\nCorrelation Matrix:")
print(correlation)

#Creating heatmap of correlation
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.show()

#Analyse discount and profit
discount_profit = (
    clean_df.groupby('discount')['profit']
    .mean()
)

print("\nAverage Profit by Discount:")
print(discount_profit)

#Finding the best-selling category

best_category = category_sales.idxmax()
best_category_sales = category_sales.max()

print("\nBest Selling Category:", best_category)
print("Category Sales:", round(best_category_sales, 2))


# most profitable region

best_region = region_profit.idxmax()
best_region_profit = region_profit.max()

print("\nMost Profitable Region:", best_region)
print("Region Profit:", round(best_region_profit, 2))

# best customer
best_customer = customer_sales.idxmax()
best_customer_sales = customer_sales.max()

print("\nBest Customer:", best_customer)
print("Customer Sales:", round(best_customer_sales, 2))

# most popular shipping mode
best_shipping = shipping_orders.idxmax()

print("\nMost Used Shipping Mode:", best_shipping)

# generate a business summary
print("\n========== INSIGHTIQ BUSINESS REPORT ==========")

print(f"1. Total Sales: {total_sales:.2f}")

print(f"2. Total Profit: {total_profit:.2f}")

print(f"3. Profit Margin: {profit_margin:.2f}%")

print(f"4. Best Category: {best_category}")

print(f"5. Most Profitable Region: {best_region}")

print(f"6. Top Customer: {best_customer}")

print(f"7. Most Used Shipping Mode: {best_shipping}")

print("================================================")

# Export analysis to Excel
with pd.ExcelWriter(
    "data/processed/insightiq_analysis_report.xlsx",
    engine="openpyxl"
) as writer:

    clean_df.to_excel(
        writer,
        sheet_name="Cleaned Data",
        index=False
    )

    category_sales.to_frame(
        name="Total Sales"
    ).to_excel(
        writer,
        sheet_name="Category Sales"
    )

    region_sales.to_frame(
        name="Total Sales"
    ).to_excel(
        writer,
        sheet_name="Region Sales"
    )

    region_profit.to_frame(
        name="Total Profit"
    ).to_excel(
        writer,
        sheet_name="Region Profit"
    )

    monthly_sales.to_frame(
        name="Total Sales"
    ).to_excel(
        writer,
        sheet_name="Monthly Sales"
    )

    yearly_sales.to_frame(
        name="Total Sales"
    ).to_excel(
        writer,
        sheet_name="Yearly Sales"
    )

print("\nInsightIQ Excel Report Generated Successfully!")







import os

# Create output folder if it doesn't exist
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
clean_df.to_excel(
    "data/processed/superstore_cleaned.xlsx",
    index=False
)

print("Cleaned dataset saved successfully!")

