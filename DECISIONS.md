# DECISIONS.md (ID: 2026201178, acer, 2026-12-18)

1. **Boş/mənfi `amount` dəyərləri:** Silindi (165 `NaN` və mənfi sətirlər gəlir hesabını pozduğu üçün). Rədd edilən alternativ: 0 və ya orta məbləğlə doldurmaq (saxta gəlir yaradır).
2. **`500x` outlier məbləğlər:** Analizdə saxlanıldı (əsas məntiq: real yüksək sifariş ehtimalı tam istisna edilmir, lakin hesabatda qeyd olundu). Rədd edilən alternativ: avtomatik silmək.
3. **Müştərisi tapılmayan sifarişlər (792 ədəd):** `left_only` sətirlər şəhər/pivot analizindən çıxarıldı. Rədd edilən alternativ: `"Unknown"` şəhəri kimi daxil etmək.
4. **Dublikat `customer_id` və `order_id`:** İlk sətir saxlanıldı (`keep="first"`). Rədd edilən alternativ: son sətri saxlamaq.
