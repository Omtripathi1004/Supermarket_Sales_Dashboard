import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("SuperMarket Analysis.csv")

print(df.head())
print(df.columns)

df["Sales"] = df["Unit price"] * df["Quantity"]

print(df[["Unit price", "Quantity", "Sales"]].head())

total_sales = df["Sales"].sum()
total_quantity = df["Quantity"].sum()
total_gross_income = df["gross income"].sum()
average_rating = df["Rating"].mean()

print("Total Sales:", round(total_sales, 2))
print("Total Quantity:", total_quantity)
print("Total Gross Income:", round(total_gross_income, 2))
print("Average Rating:", round(average_rating, 2))

# Sales by Product Line

product_sales = (
    df.groupby("Product line")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(product_sales)


product_sales.plot(
    kind="bar",
    figsize=(10,5)
)

plt.title("Sales by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# branch analysis

branch_sales = (
    df.groupby("Branch")["Sales"]
    .sum()
)

print(branch_sales)

branch_sales.plot(
    kind="bar",
    figsize=(6,4)
)

plt.title("Sales by Branch")
plt.xlabel("Branch")
plt.ylabel("Sales")

plt.show()

# city analysis

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(city_sales)

city_sales.plot(
    kind="bar",
    figsize=(8,4)
)

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Sales")

plt.show()

# payment analysis

payment_count = df["Payment"].value_counts()

print(payment_count)
payment_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(6,6)
)

plt.title("Payment Method Distribution")
plt.ylabel("")

plt.show()

# customer type analysis
customer_sales = (
    df.groupby("Customer type")["Sales"]
    .sum()
)

print(customer_sales)
customer_sales.plot(
    kind="bar",
    figsize=(6,4)
)

plt.title("Sales by Customer Type")
plt.xlabel("Customer Type")
plt.ylabel("Sales")

plt.show()

# gross income analysis

gross_income = (
    df.groupby("Product line")["gross income"]
    .sum()
    .sort_values(ascending=False)
)

print(gross_income)
gross_income.plot(
    kind="bar",
    figsize=(10,5)
)

plt.title("Gross Income by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Gross Income")

plt.show()

# exploring in the tableau

df.to_csv(
    "cleaned_supermarket_sales.csv",
    index=False
)

print("File exported successfully.")
