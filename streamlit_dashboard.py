import streamlit as st
import pandas as pd
import numpy as np

from src.data_loader import load_data
from src.model_core import choose_best_supplier
from src.scenarios import run_fixed_mix
from src.optimizer import optimize_supplier_mix
from src.analytics import supplier_stats
from src.negotiation import run_negotiation_scenarios

st.set_page_config(page_title="Supplier Dashboard ULTRA", layout="wide")

st.title("🚀 Supplier Optimization Dashboard ULTRA")

# =========================================
# 📂 FILE UPLOAD
# =========================================
uploaded_file = st.file_uploader("Загрузи Excel файл", type=["xlsx"])

if uploaded_file:

    df = load_data(uploaded_file)
    st.success("Файл загружен")

    result = choose_best_supplier(df)
    stats = supplier_stats(result)

    # =========================================
    # 📊 KPI PANEL
    # =========================================
    total_profit = result["profit"].sum()
    avg_margin = result["margin"].mean()
    sku_count = len(result)

    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Общая прибыль", f"{total_profit:,.0f}")
    col2.metric("📊 Средняя маржа", f"{avg_margin:.2%}")
    col3.metric("📦 SKU", sku_count)

    # =========================================
    # 📊 SUPPLIER ANALYTICS
    # =========================================
    st.subheader("📊 Аналитика поставщиков")

    col1, col2 = st.columns(2)

    with col1:
        st.bar_chart(stats["profit"])

    with col2:
        st.bar_chart(stats["margin"])

    # =========================================
    # 🔥 HEATMAP (PRO уровень)
    # =========================================
    st.subheader("🔥 Heatmap прибыльности")

    pivot = result.pivot_table(
        index="supplier",
        values="profit",
        aggfunc="sum"
    )

    st.dataframe(pivot.style.background_gradient(cmap="RdYlGn"))

    # =========================================
    # 🎯 MIX CONTROL
    # =========================================
    st.subheader("🎯 Управление миксом")

    aikraft = st.slider("Aikraft", 0.0, 1.0, 0.3)
    bbgr = st.slider("BBGR", 0.0, 1.0, 0.5)
    sl = st.slider("SL", 0.0, 1.0, 0.2)

    total_share = aikraft + bbgr + sl

    if total_share > 0:
        shares = {
            "aikraft": aikraft / total_share,
            "bbgr": bbgr / total_share,
            "sl": sl / total_share
        }

        scenario_df, total = run_fixed_mix(df, shares)

        col1, col2, col3 = st.columns(3)
        col1.metric("Выручка", f"{total['revenue']:.0f}")
        col2.metric("Прибыль", f"{total['profit']:.0f}")
        col3.metric("Маржа", f"{total['margin']:.2%}")

    # =========================================
    # 💣 NEGOTIATION SIMULATOR
    # =========================================
    st.subheader("💣 Симулятор переговоров")

    nego = run_negotiation_scenarios(df)

    st.line_chart(
        nego.pivot(index="discount", columns="supplier", values="profit")
    )

    # =========================================
    # 🚀 OPTIMIZER
    # =========================================
    st.subheader("🚀 Оптимизация")

    if st.button("Найти максимум прибыли"):
        best_mix, best_profit, _ = optimize_supplier_mix(df)

        st.success("Готово")
        st.write("Лучший микс:", best_mix)
        st.write("Прибыль:", round(best_profit, 2))

    # =========================================
    # 🤖 SIMPLE ML ПРОГНОЗ
    # =========================================
    st.subheader("🤖 Прогноз прибыли (симуляция)")

    noise = np.random.normal(0, result["profit"].std(), len(result))
    forecast = result["profit"] + noise * 0.3

    forecast_df = pd.DataFrame({
        "sku": result["sku"],
        "current_profit": result["profit"],
        "forecast_profit": forecast
    })

    st.line_chart(forecast_df.set_index("sku")[["current_profit", "forecast_profit"]])

    # =========================================
    # 🏆 TOP SKU + ФИЛЬТР
    # =========================================
    st.subheader("🏆 ТОП SKU")

    top_n = st.slider("Сколько SKU показать", 5, 50, 10)

    top_sku = result.sort_values("profit", ascending=False).head(top_n)
    st.dataframe(top_sku)

    # =========================================
    # 📥 DOWNLOAD REPORT
    # =========================================
    st.subheader("📥 Скачать отчет")

    csv = result.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Скачать CSV",
        data=csv,
        file_name="supplier_report.csv",
        mime="text/csv"
    )

    # =========================================
    # 🧠 AUTO STRATEGY AI
    # =========================================
    st.subheader("🧠 AI стратегия")

    best_supplier = stats["profit"].idxmax()
    worst_supplier = stats["profit"].idxmin()

    if st.button("Сгенерировать стратегию"):
        st.success(f"""
        🔥 Стратегия:

        — Упор на: {best_supplier}
        — Сократить: {worst_supplier}
        — Переговоры: начать с {best_supplier}
        — Потенциал роста: высокий

        💡 Рекомендация:
        Зафиксировать цены с топ-поставщиком и диверсифицировать риск
        """)

else:
    st.info("Загрузи Excel файл")