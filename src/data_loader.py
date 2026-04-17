import pandas as pd
import numpy as np


def load_data(filepath: str) -> pd.DataFrame:
    df_raw = pd.read_excel(filepath, sheet_name="BBGR-St.louise")
    df_raw = df_raw.dropna(how="all").reset_index(drop=True)

    # =====================================================
    # 🔥 ТОЧНЫЙ МАППИНГ ПО НАЗВАНИЯМ
    # =====================================================

    df = pd.DataFrame()

    df["sku"] = df_raw["N"]
    df["volume_total"] = df_raw["Доля в шт"]

    # 👉 закупка
    df["purchase_aikraft"] = df_raw["Цена опт Айкрафт"]
    df["purchase_bbgr"] = df_raw["Цена опт BBGR"]
    df["purchase_sl"] = df_raw["Цена опт St. Louise"]

    # 👉 розница (берём сценарий "цены -")
    df["retail_aikraft"] = df_raw["Цена розн Айкрафт (-)"]
    df["retail_bbgr"] = df_raw["Цена розн BBGR  (-)"]
    df["retail_sl"] = df_raw["Цена розн St. Louise  (-)"]

    # =====================================================
    # 🔹 очистка чисел
    # =====================================================

    def clean_numeric(series):
        return pd.to_numeric(
            series.astype(str)
            .str.replace(" ", "", regex=False)
            .str.replace(",", ".", regex=False),
            errors="coerce"
        )

    for col in df.columns:
        if col != "sku":
            df[col] = clean_numeric(df[col])

    # =====================================================
    # 🔹 фильтрация
    # =====================================================

    df = df[df["sku"].notna()]
    df = df[df["volume_total"] > 0]

    # =====================================================
    # 🔹 флаги
    # =====================================================

    df["has_bbgr"] = df["purchase_bbgr"].notna()
    df["has_sl"] = df["purchase_sl"].notna()

    # =====================================================
    # 🔹 финал
    # =====================================================

    print("\n✅ CLEAN DATA:")
    print(df.head())

    print("\n📊 SUMMARY:")
    print(df.describe())

    return df