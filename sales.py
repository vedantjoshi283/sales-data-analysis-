
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

data = {
    "Product": ["Laptop", "Mobile", "Mouse", "Keyboard", "Monitor"],
    "Price": [50000, 20000, 500, 1000, 12000],
    "Quantity": [2, 3, 10, 5, 2]
}

df = pd.DataFrame(data)

df["Total Sales"] = df["Price"] * df["Quantity"]

print("\n===== SALES DATA =====")
print(df)

print("\n===== SALES SUMMARY =====")
print("Total Revenue:", df["Total Sales"].sum())
print("Average Price:", df["Price"].mean())
print("Total Products:", len(df))
print("Highest Revenue:", df["Total Sales"].max())
print("Lowest Revenue:", df["Total Sales"].min())

plt.figure(figsize=(9, 5))
plt.bar(df["Product"], df["Total Sales"])
plt.title("Product Wise Sales Analysis")
plt.xlabel("Products")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("sales_chart.png")

print("\nGraph saved successfully!")
