import pandas as pd
from src.model_core import choose_best_supplier


def simulate_discount(df, supplier_name, discount_pct):
    """
    Применяем скидку к закупочной цене поставщика
    """

    df_copy = df.copy()

    col = f"purchase_{supplier_name}"

    if col not in df_copy.columns:
        raise ValueError(f"{supplier_name} not found")

    # применяем скидку
    df_copy[col] = df_copy[col] * (1 - discount_pct)

    result = choose_best_supplier(df_copy)

    total = result[["revenue", "cost", "profit"]].sum()
    total["margin"] = total["profit"] / total["revenue"]

    return result, total


def run_negotiation_scenarios(df):
    scenarios = []

    for supplier in ["aikraft", "bbgr", "sl"]:
        for discount in [0.05, 0.1, 0.15]:

            _, total = simulate_discount(df, supplier, discount)

            scenarios.append({
                "supplier": supplier,
                "discount": discount,
                "profit": total["profit"],
                "margin": total["margin"]
            })

    return pd.DataFrame(scenarios).sort_values("profit", ascending=False)