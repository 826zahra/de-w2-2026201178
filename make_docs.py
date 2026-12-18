import getpass
from datetime import date
import pandas as pd

sid = "2026201178"
user_name = getpass.getuser()
today = date.today().isoformat()

log_df = pd.read_csv("cleaning_log.csv")
log_md = log_df.to_markdown(index=False)

decisions = f"""# DECISIONS.md (ID: {sid}, {user_name}, {today})

1. **Boş/mənfi `amount` dəyərləri:** Silindi (165 `NaN` və mənfi sətirlər gəlir hesabını pozduğu üçün). Rədd edilən alternativ: 0 və ya orta məbləğlə doldurmaq (saxta gəlir yaradır).
2. **`500x` outlier məbləğlər:** Analizdə saxlanıldı (əsas məntiq: real yüksək sifariş ehtimalı tam istisna edilmir, lakin hesabatda qeyd olundu). Rədd edilən alternativ: avtomatik silmək.
3. **Müştərisi tapılmayan sifarişlər (792 ədəd):** `left_only` sətirlər şəhər/pivot analizindən çıxarıldı. Rədd edilən alternativ: `"Unknown"` şəhəri kimi daxil etmək.
4. **Dublikat `customer_id` və `order_id`:** İlk sətir saxlanıldı (`keep="first"`). Rədd edilən alternativ: son sətri saxlamaq.
"""

report = f"""# REPORT.md — Həftə 2 (ID: {sid})

- **Başlanğıc sətir sayı:** `customers` = 2202, `orders` = 61543
- **Son sətir sayı:** `customers` = 2178, `orders` = 58820
- **Müştərisi tapılmayan sifarişlər:** 792
- **1-ci və 2-ci sifariş arası günlərin medianı:** 9.0
- **Ən çox gəlir:** Lənkəran / 2026-02 (165795.96)
- **Outlier qərarı:** `500x` outlier-lər saxlanılıb; əsas səbəb məlumat itkisini azaltmaqdır.
- **pandas vs Polars lazy:** Hər ikisi eyni şəhər × ay gəlir nəticəsini verdi; Polars `explain()` planında sütun/filter optimallaşdırması və `PROJECT 2/4 COLUMNS` görünür.

## Təmizləmə jurnalı (`cleaning_log.csv`)
{log_md}
"""

ai_usage = f"""# AI_USAGE.md (ID: {sid}, {today})

- **Harada istifadə olundu:** `gen_w2.py` icrası, `inspect_data.py`, `clean_and_log.py`, `join_and_analyze.py`, `compare_polars.py` (`schema_overrides` düzəlişi) və sənədlərin qaralaması.
- **Necə yoxlandı:** Bütün skriptlər lokal mühitdə öz `2026201178` datası ilə işə salınıb nəticələri müqayisə edildi.
"""

open("DECISIONS.md", "w", encoding="utf-8").write(decisions.strip() + "\n")
open("REPORT.md", "w", encoding="utf-8").write(report.strip() + "\n")
open("AI_USAGE.md", "w", encoding="utf-8").write(ai_usage.strip() + "\n")
print("Sənədlər yaradıldı.")