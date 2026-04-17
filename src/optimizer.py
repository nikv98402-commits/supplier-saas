import numpy as np
import pandas as pd

from src.scenarios import run_fixed_mix


def optimize_supplier_mix(df, steps=20):
    """
    Перебираем комбинации долей поставщиков
    и ищем максимальную прибыль
    """

    best_profit = -np.inf
    best_mix = None
    results = []

    grid = np.linspace(0, 1, steps)

    for a in grid:
        for b in grid:
            c = 1 - a - b

            if c < 0 or c > 1:
                continue

            shares = {
                "aikraft": a,
                "bbgr": b,
                "sl": c
            }

            _, total = run_fixed_mix(df, shares)

            profit = total["profit"]

            results.append({
                "aikraft": a,
                "bbgr": b,
                "sl": c,
                "profit": profit,
                "margin": total["margin"]
            })

            if profit > best_profit:
                best_profit = profit
                best_mix = shares

    results_df = pd.DataFrame(results)

    return best_mix, best_profit, results_df