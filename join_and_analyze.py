import pandas as pd

customers = pd.read_parquet("customers_clean.parquet")
orders = pd.read_parquet("orders_clean.parquet")

merged = orders.merge(
    customers[["customer_id", "city_clean", "email", "phone"]],
    on="customer_id",
    how="left",
    validate="many_to_one",
    indicator=True,
)

missing_cust = merged[merged["_merge"] == "left_only"]
print("Musterisi tapilmayan sifaris sayi:", len(missing_cust))

# Tapilmayan musterili sifarisleri analizden cixaririq (sebeb: seher/pivot hesablana bilmir)
valid = merged[merged["_merge"] == "both"].copy()
valid["month"] = valid["order_date_dt"].dt.to_period("M").astype(str)

# (a) Seher x ay gelir pivot cedveli (yalniz tamamlanmis sifarisler)
completed = valid[valid["status_clean"] == "completed"]
pivot_rev = completed.pivot_table(
    index="city_clean",
    columns="month",
    values="amount_num",
    aggfunc="sum",
    fill_value=0,
)
print("\n(a) Seher x ay gelir pivot cedveli (completed):")
print(pivot_rev.round(2))

# (b) Musterinin 1-ci ve 2-ci sifarisi arasindaki gunlerin mediani
ordered = valid.sort_values(["customer_id", "order_date_dt", "order_id"])
top2 = ordered.groupby("customer_id").head(2)
diffs = top2.groupby("customer_id")["order_date_dt"].agg(
    lambda s: (s.iloc[1] - s.iloc[0]).days if len(s) == 2 else None
).dropna()
print("\n(b) 1-ci ve 2-ci sifaris arasi gunlerin mediani:", diffs.median())

# (c) Gelirin en cox oldugu ay ve seher
city_month = (
    completed.groupby(["city_clean", "month"])["amount_num"]
    .sum()
    .reset_index(name="revenue")
)
top_row = city_month.sort_values("revenue", ascending=False).iloc[0]
print(f"\n(c) En cox gelir: {top_row['city_clean']} / {top_row['month']} ({top_row['revenue']:.2f})")
