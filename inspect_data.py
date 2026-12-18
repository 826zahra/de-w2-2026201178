import pandas as pd

customers = pd.read_json("customers_2026201178.jsonl", lines=True)
orders = pd.read_csv("orders_2026201178.csv")

print("=== CUSTOMERS ===")
print("shape:", customers.shape)
print(customers.info())
print("isna().sum():\n", customers.isna().sum())
print("city value_counts:\n", customers["city"].value_counts(dropna=False))

print("\n=== ORDERS ===")
print("shape:", orders.shape)
print(orders.info())
print("isna().sum():\n", orders.isna().sum())
print("status value_counts:\n", orders["status"].value_counts(dropna=False))
