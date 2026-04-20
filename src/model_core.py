import pandas as pd
import numpy as np

from ml_model import train_model, predict_volume


# ==============================
# Скоринг поставщика
# ==============================
def calculate_score(volume, revenue, cost):
    profit = revenue - cost

    margin = 0
    if revenue > 0:
        margin = profit / revenue

    score = (
        profit * 0.6 +
        revenue * 0.2 +
        margin * 1000 * 0.2
    )

    return score, profit


# ==============================
# Основная функция (ML версия)
# ==============================
def choose_best_supplier(df):
    results = []

    # 🔥 обучаем модель один раз
    model = train_model(df)

    for _, row in df.iterrows():

        suppliers = []

        def evaluate(supplier_name, retail, purchase):
            # 💣 ML вместо формулы
            volume = predict_volume(
                model,
                retail,
                purchase
            )

            revenue = volume * retail
            cost = volume * purchase

            score, profit = calculate_score(volume, revenue, cost)

            return {
                "supplier": supplier_name,
                "volume": volume,
                "revenue": revenue,
                "cost": cost,
                "profit": profit,
                "score": score
            }

        # AIKRAFT
        if not pd.isna(row["purchase_aikraft"]):
            suppliers.append(
                evaluate("aikraft", row["retail_aikraft"], row["purchase_aikraft"])
            )

        # BBGR
        if row.get("has_bbgr"):
            suppliers.append(
                evaluate("bbgr", row["retail_bbgr"], row["purchase_bbgr"])
            )

        # ST LOUISE
        if row.get("has_sl"):
            suppliers.append(
                evaluate("sl", row["retail_sl"], row["purchase_sl"])
            )

        if suppliers:
            best = max(suppliers, key=lambda x: x["score"])

            results.append({
                "sku": row["sku"],
                "supplier": best["supplier"],
                "volume": best["volume"],
                "revenue": best["revenue"],
                "cost": best["cost"],
                "profit": best["profit"],
                "score": best["score"]
            })

    return pd.DataFrame(results)