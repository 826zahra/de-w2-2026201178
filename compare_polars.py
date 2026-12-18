import time
import pandas as pd
import polars as pl

city_map = {
    "bakı": "Bakı", "baku": "Bakı", "baki": "Bakı",
    "gəncə": "Gəncə", "gence": "Gəncə", "ganja": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}

def run_pandas():
    t0 = time.perf_counter()
    cust = pd.read_json("customers_2026201178.jsonl", lines=True).drop_duplicates("customer_id")
    cust["city_clean"] = cust["city"].astype(str).str.strip().str.lower().map(city_map)
    ords = pd.read_csv("orders_2026201178.csv").drop_duplicates("order_id")
    ords["status_clean"] = ords["status"].astype(str).str.strip().str.lower()
    ords["dt"] = pd.to_datetime(ords["order_date"], format="%d.%m.%Y", errors="coerce")
    ords["amt"] = pd.to_numeric(ords["amount"], errors="coerce")
    ords = ords[(ords["dt"] <= pd.Timestamp("2026-12-18")) & ords["amt"].notna() & (ords["amt"] >= 0)]
    m = ords.merge(cust[["customer_id", "city_clean"]], on="customer_id", how="inner")
    m = m[m["status_clean"] == "completed"].copy()
    m["month"] = m["dt"].dt.to_period("M").astype(str)
    piv = m.pivot_table(index="city_clean", columns="month", values="amt", aggfunc="sum", fill_value=0)
    return time.perf_counter() - t0, piv

def run_polars_lazy():
    t0 = time.perf_counter()
    cust = (
        pl.scan_ndjson("customers_2026201178.jsonl")
        .unique(subset=["customer_id"], keep="first")
        .with_columns(
            pl.col("city").cast(pl.Utf8).str.strip_chars().str.to_lowercase().replace(city_map).alias("city_clean")
        )
    )
    ords = (
        pl.scan_csv("orders_2026201178.csv", schema_overrides={"amount": pl.Utf8})
        .unique(subset=["order_id"], keep="first")
        .with_columns(
            pl.col("status").cast(pl.Utf8).str.strip_chars().str.to_lowercase().alias("status_clean"),
            pl.col("order_date").str.strptime(pl.Date, "%d.%m.%Y", strict=False).alias("dt"),
            pl.col("amount").cast(pl.Float64, strict=False).alias("amt"),
        )
        .filter(
            (pl.col("dt") <= pl.date(2026, 12, 18))
            & pl.col("amt").is_not_null()
            & (pl.col("amt") >= 0)
            & (pl.col("status_clean") == "completed")
        )
        .with_columns(pl.col("dt").dt.strftime("%Y-%m").alias("month"))
    )
    q = (
        ords.join(cust.select(["customer_id", "city_clean"]), on="customer_id", how="inner")
        .group_by(["city_clean", "month"])
        .agg(pl.col("amt").sum().alias("revenue"))
    )
    plan = q.explain()
    df = q.collect()
    return time.perf_counter() - t0, df, plan

pd_times = [run_pandas()[0] for _ in range(3)]
pl_runs = [run_polars_lazy() for _ in range(3)]
pl_times = [r[0] for r in pl_runs]

print(f"pandas orta vaxt (3 olcme): {sum(pd_times)/3:.3f} s")
print(f"polars lazy orta vaxt (3 olcme): {sum(pl_times)/3:.3f} s")
print("\n=== POLARS EXPLAIN ===")
print(pl_runs[0][2])
print("\n=== POLARS PIVOT (sample) ===")
print(pl_runs[0][1].pivot(on="month", index="city_clean", values="revenue").sort("city_clean"))
