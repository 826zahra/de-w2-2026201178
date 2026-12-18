# REPORT.md — Həftə 2 (ID: 2026201178)

- **Başlanğıc sətir sayı:** `customers` = 2202, `orders` = 61543
- **Son sətir sayı:** `customers` = 2178, `orders` = 58820
- **Müştərisi tapılmayan sifarişlər:** 792
- **1-ci və 2-ci sifariş arası günlərin medianı:** 9.0
- **Ən çox gəlir:** Lənkəran / 2026-02 (165795.96)
- **Outlier qərarı:** `500x` outlier-lər saxlanılıb; əsas səbəb məlumat itkisini azaltmaqdır.
- **pandas vs Polars lazy:** Hər ikisi eyni şəhər × ay gəlir nəticəsini verdi; Polars `explain()` planında sütun/filter optimallaşdırması və `PROJECT 2/4 COLUMNS` görünür.

## Təmizləmə jurnalı (`cleaning_log.csv`)
| addim                  |   evvel_setir |   sonra_setir |   tesir_eden_setir | sebeb                                                     |
|:-----------------------|--------------:|--------------:|-------------------:|:----------------------------------------------------------|
| customers_dedup        |          2202 |          2178 |                 24 | Tekrarlanan customer_id setirleri silindi                 |
| city_normalize         |          2178 |          2178 |               1325 | Seher adlari standartlasdirildi                           |
| orders_dedup           |         61543 |         61178 |                365 | Tekrarlanan order_id setirleri silindi                    |
| future_date_filter     |         61178 |         59242 |               1936 | Gelecek tarixli (2026-12-18 sonrasi) sifarisler cixarildi |
| amount_null_neg_filter |         59242 |         58820 |                422 | Bos (NaN) ve menfi amount setirleri cixarildi             |
