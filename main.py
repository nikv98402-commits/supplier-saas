import os

from src.data_loader import load_data
from src.model_core import choose_best_supplier
from src.scenarios import run_fixed_mix
from src.optimizer import optimize_supplier_mix
from src.analytics import supplier_stats, sku_switch_analysis, profit_per_sku
from src.negotiation import run_negotiation_scenarios
from src.reporting import print_russian_report
from src.visualization import (
    plot_negotiation_results,
    plot_supplier_profit,
    plot_top_sku
)


if __name__ == "__main__":

    # =========================================
    # 📂 ЗАГРУЗКА ДАННЫХ
    # =========================================
    FILE = os.path.join(os.getcwd(), "data", "prices.xlsx")

    print("🔄 Загрузка данных...")
    df = load_data(FILE)

    # =========================================
    # ⚙️ БАЗОВАЯ МОДЕЛЬ
    # =========================================
    print("\n⚙️ Запуск базовой модели...")
    result = choose_best_supplier(df)

    print("\n📦 РЕЗУЛЬТАТ (первые строки):")
    print(result.head())

    # =========================================
    # 🎯 СЦЕНАРИЙ
    # =========================================
    shares = {
        "aikraft": 0.5,
        "bbgr": 0.3,
        "sl": 0.2
    }

    print("\n🎯 Запуск сценария...")
    scenario_df, total = run_fixed_mix(df, shares)

    print("\n📊 ИТОГ СЦЕНАРИЯ:")
    print(total)

    # =========================================
    # 🚀 ОПТИМИЗАЦИЯ
    # =========================================
    print("\n🚀 Поиск оптимального микса поставщиков...")

    best_mix, best_profit, results_df = optimize_supplier_mix(df)

    print("\n🏆 ЛУЧШИЙ МИКС:")
    print(best_mix)

    print("\n💰 ЛУЧШАЯ ПРИБЫЛЬ:")
    print(best_profit)

    # =========================================
    # 📊 АНАЛИТИКА
    # =========================================
    print("\n📊 АНАЛИТИКА ПО ПОСТАВЩИКАМ:")

    stats = supplier_stats(result)
    print(stats)

    print("\n🚨 SKU, ГДЕ НЕ BBGR:")
    non_bbgr = sku_switch_analysis(result)
    print(non_bbgr.head())

    print("\n💰 ТОП ПРИБЫЛЬНЫХ SKU:")
    print(profit_per_sku(result).head())

    # =========================================
    # 💣 ПЕРЕГОВОРЫ
    # =========================================
    print("\n💣 СЦЕНАРИИ ПЕРЕГОВОРОВ:")

    nego = run_negotiation_scenarios(df)
    print(nego)

    # =========================================
    # 📊 РУССКИЙ ОТЧЕТ (ДЛЯ БИЗНЕСА)
    # =========================================
    print_russian_report(stats, non_bbgr, nego)

    # =========================================
    # 📈 ВИЗУАЛИЗАЦИЯ
    # =========================================
    print("\n📈 Строим графики...")

    plot_negotiation_results(nego)
    plot_supplier_profit(stats)
    plot_top_sku(result)