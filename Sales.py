import pandas as pd
import numpy as np

# -----------------------------
# Load dataset (sample data)
# -----------------------------
data = {
    "order_id": range(1, 11),
    "customer_id": [101, 102, 101, 103, 104, 102, 105, 101, 103, 104],
    "order_amount": [120, 75, 200, 50, 300, 130, 90, 180, 60, 220],
    "order_date": pd.date_range(start="2024-01-01", periods=10, freq="D")
}

df = pd.DataFrame(data)

# -----------------------------
# Data cleaning & validation
# -----------------------------
df["order_amount"] = np.where(df["order_amount"] < 0, 0, df["order_amount"])

# -----------------------------
# Revenue metrics
# -----------------------------
total_revenue = np.sum(df["order_amount"])
average_order_value = np.mean(df["order_amount"])

# Revenue per customer
revenue_per_customer = (
    df.groupby("customer_id")["order_amount"]
      .sum()
      .sort_values(ascending=False)
)

# -----------------------------
# Customer behavior metrics
# -----------------------------
order_counts = df["customer_id"].value_counts()
repeat_customers = order_counts[order_counts > 1].count()

# -----------------------------
# Time-based analysis
# -----------------------------
df["day"] = df["order_date"].dt.day_name()
daily_revenue = df.groupby("day")["order_amount"].sum()

# -----------------------------
# Output results
# -----------------------------
print("Total Revenue:", total_revenue)
print("Average Order Value:", round(average_order_value, 2))
print("\nRevenue per Customer:\n", revenue_per_customer)
print("\nRepeat Customers:", repeat_customers)
print("\nDaily Revenue:\n", daily_revenue)