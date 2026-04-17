import pandas as pd
import numpy as np


# =========================================
# 📉 DEMAND MODEL
# =========================================
def adjust_volume(base_volume, base_price, new_price, elasticity=1.3):

    if new_price <= 0 or base_price <= 0:
        return 0

    volume = base_volume * (base_price / new_price) ** elasticity

    # ограничение роста
    return min(volume, base_volume * 3)


# =========================================
# 💰 ECONOMICS
# =========================================
def safe_calc(revenue, cost):
    profit = revenue - cost
    margin = profit / revenue if revenue > 0 else 0
    return profit, margin


# =========================================
# 🧠 MAIN MODEL
# =========================================
def choose_best_supplier(df, elasticity=1.3):

    results = []

    for _, row in df.iterrows():

        base_volume = row.get("volume_total", 0)
        base_price = row.get("retail_aikraft", 0)

        if base_volume <= 0 or base_price <= 0:
            continue

        suppliers = []

        def calc_supplier(name, retail, purchase):
            volume = adjust_volume(base_volume, base_price, retail, elasticity)
            revenue = volume * retail
            cost = volume * purchase
            profit, margin = safe_calc(revenue, cost)

            return {
                "supplier": name,
                "volume": volume,
                "revenue": revenue,
                "cost": cost,
                "profit": profit,
                "margin": margin
            }

        # AIKRAFT
        if not pd.isna(row.get("purchase_aikraft")):
            suppliers.append(calc_supplier(
                "aikraft",
                row.get("retail_aikraft", 0),
                row.get("purchase_aikraft", 0)
            ))

        # BBGR
        if row.get("has_bbgr"):
            suppliers.append(calc_supplier(
                "bbgr",
                row.get("retail_bbgr", 0),
                row.get("purchase_bbgr", 0)
            ))

        # SL
        if row.get("has_sl"):
            suppliers.append(calc_supplier(
                "sl",
                row.get("retail_sl", 0),
                row.get("purchase_sl", 0)
            ))

        if not suppliers:
            continue

        # =========================================
        # 🎯 SCORE (profit + margin)
        # =========================================
        for s in suppliers:
            s["score"] = s["profit"] * 0.7 + s["margin"] * 1000 * 0.3

        best = max(suppliers, key=lambda x: x["score"])

        results.append({
            "sku": row["sku"],
            "supplier": best["supplier"],
            "volume": best["volume"],
            "revenue": best["revenue"],
            "cost": best["cost"],
            "profit": best["profit"],
            "margin": best["margin"],
            "score": best["score"]
        })

    result_df = pd.DataFrame(results)

    if result_df.empty:
        return result_df

    # =========================================
    # 📊 PORTFOLIO METRICS
    # =========================================
    total_revenue = result_df["revenue"].sum()
    total_profit = result_df["profit"].sum()

    result_df["weighted_margin"] = (
        total_profit / total_revenue if total_revenue > 0 else 0
    )

    # =========================================
    # 💣 HHI (концентрация)
    # =========================================
    supplier_share = result_df.groupby("supplier")["revenue"].sum() / total_revenue

    hhi = (supplier_share ** 2).sum()

    # =========================================
    # ⚠️ RISK PENALTY
    # =========================================
    risk_penalty = 0

    if hhi > 0.6:
        risk_penalty = total_profit * 0.2
    elif hhi > 0.4:
        risk_penalty = total_profit * 0.1

    # =========================================
    # 🔄 STRESS TEST (если поставщик пропал)
    # =========================================
    stress_results = {}

    for supplier in supplier_share.index:

        reduced_df = result_df[result_df["supplier"] != supplier]

        stress_profit = reduced_df["profit"].sum()
        stress_results[supplier] = stress_profit

    worst_case_profit = min(stress_results.values())

    # =========================================
    # 🧠 FINAL SCORE
    # =========================================
    final_score = total_profit - risk_penalty

    # =========================================
    # 📦 META INFO
    # =========================================
    result_df.attrs["total_profit"] = total_profit
    result_df.attrs["total_revenue"] = total_revenue
    result_df.attrs["weighted_margin"] = result_df["weighted_margin"].iloc[0]
    result_df.attrs["hhi"] = hhi
    result_df.attrs["risk_penalty"] = risk_penalty
    result_df.attrs["final_score"] = final_score
    result_df.attrs["stress_test"] = stress_results
    result_df.attrs["worst_case_profit"] = worst_case_profit

    return result_df