def print_russian_report(stats, non_bbgr, nego):
    print("\n" + "="*50)
    print("📊 ОТЧЕТ ДЛЯ БИЗНЕСА")
    print("="*50)

    # =========================================
    # 🏆 ПОСТАВЩИКИ
    # =========================================
    print("\n🏆 ПОСТАВЩИКИ:")

    for supplier, row in stats.iterrows():
        print(
            f"\n➡ {supplier.upper()}:"
            f"\n   Выручка: {row['revenue']:.0f}"
            f"\n   Прибыль: {row['profit']:.0f}"
            f"\n   Маржа: {row['margin']:.2%}"
            f"\n   SKU: {int(row['sku_count'])}"
        )

    # =========================================
    # 🚨 НЕ BBGR
    # =========================================
    print("\n🚨 SKU, ГДЕ BBGR ПРОИГРЫВАЕТ:")

    if len(non_bbgr) == 0:
        print("Нет таких SKU")
    else:
        for _, row in non_bbgr.head(5).iterrows():
            print(
                f"SKU {int(row['sku'])}: {row['supplier']} "
                f"(прибыль {row['profit']:.0f})"
            )

    # =========================================
    # 💣 ПЕРЕГОВОРЫ
    # =========================================
    print("\n💣 ПЕРЕГОВОРЫ:")

    top = nego.iloc[0]

    print(
        f"\nЛучший сценарий:\n"
        f"➡ Поставщик: {top['supplier']}\n"
        f"➡ Скидка: {int(top['discount']*100)}%\n"
        f"➡ Прибыль: {top['profit']:.0f}\n"
        f"➡ Маржа: {top['margin']:.2%}"
    )

    print("\n📌 РЕКОМЕНДАЦИИ:")

    print("1. BBGR — основной поставщик (максимальная прибыль)")
    print("2. SL и AIKRAFT использовать точечно (по SKU)")
    print("3. Вести переговоры в первую очередь с лидером сценария")