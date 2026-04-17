import pandas as pd
from src.model_core import adjust_volume


def run_fixed_mix(df, shares, elasticity=1.3):

    results = []

    for _, row in df.iterrows():

        base_volume = row["volume_total"]
        base_price = row["retail_aikraft"]

        for supplier, share in shares.items():

            if supplier == "bbgr" and not row["has_bbgr"]:
                continue
            if supplier == "sl" and not row["has_sl"]:
                continue

            if supplier == "aikraft":
                purchase = row["purchase_aikraft"]
                retail = row["retail_aikraft"]

            elif supplier == "bbgr":
                purchase = row["purchase_bbgr"]
                retail = row["retail_bbgr"]

            else:
                purchase = row["purchase_sl"]
                retail = row["retail_sl"]

            volume = adjust_volume(
                base_volume,
                base_price,
                retail,
                elasticity
            ) * share

            revenue = volume * retail
            cost = volume * purchase
            profit = revenue - cost

            results.append({
                "sku": row["sku"],
                "supplier": supplier,
                "volume": volume,
                "revenue": revenue,
                "cost": cost,
                "profit": profit
            })

    result_df = pd.DataFrame(results)

    total = result_df[["revenue", "cost", "profit"]].sum()
    total["margin"] = total["profit"] / total["revenue"]

    return result_df, total