import pandas as pd

customers = pd.read_json("customers_2026201178.jsonl", lines=True)
orders = pd.read_csv("orders_2026201178.csv")
logs = []

def add_log(step, before_n, after_n, affected, reason):
    logs.append({
        "addim": step,
        "evvel_setir": before_n,
        "sonra_setir": after_n,
        "tesir_eden_setir": affected,
        "sebeb": reason,
    })

# 1. Customers deduplication
b = len(customers)
customers = customers.drop_duplicates(subset=["customer_id"], keep="first").copy()
add_log("customers_dedup", b, len(customers), b - len(customers), "Tekrarlanan customer_id setirleri silindi")

# 2. City normalization
city_map = {
    "bakı": "Bakı", "baku": "Bakı", "baki": "Bakı",
    "gəncə": "Gəncə", "gence": "Gəncə", "ganja": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}
raw_city = customers["city"].astype(str)
norm_city = raw_city.str.strip().str.lower().map(city_map).fillna(raw_city.str.strip())
changed_city = int((raw_city != norm_city).sum())
customers["city_clean"] = norm_city
add_log("city_normalize", len(customers), len(customers), changed_city, "Seher adlari standartlasdirildi")

# 3. Orders exact/id deduplication
b = len(orders)
orders = orders.drop_duplicates(subset=["order_id"], keep="first").copy()
add_log("orders_dedup", b, len(orders), b - len(orders), "Tekrarlanan order_id setirleri silindi")

# 4. Status & date parsing
orders["status_clean"] = orders["status"].astype(str).str.strip().str.lower()
orders["order_date_dt"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y", errors="coerce")
future_mask = orders["order_date_dt"] > pd.Timestamp("2026-12-18")
b = len(orders)
orders = orders[~future_mask].copy()
add_log("future_date_filter", b, len(orders), int(future_mask.sum()), "Gelecek tarixli (2026-12-18 sonrasi) sifarisler cixarildi")

# 5. Amount cleaning (NaN & negative removed; keep outliers for decision log)
orders["amount_num"] = pd.to_numeric(orders["amount"], errors="coerce")
bad_amt = orders["amount_num"].isna() | (orders["amount_num"] < 0)
b = len(orders)
orders = orders[~bad_amt].copy()
add_log("amount_null_neg_filter", b, len(orders), int(bad_amt.sum()), "Bos (NaN) ve menfi amount setirleri cixarildi")

pd.DataFrame(logs).to_csv("cleaning_log.csv", index=False)
orders.to_parquet("orders_clean.parquet", index=False)
customers.to_parquet("customers_clean.parquet", index=False)
print("cleaning_log.csv yaradildi. Setir saylari:", len(customers), len(orders))
