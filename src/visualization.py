import matplotlib
matplotlib.use('TkAgg')  # чтобы графики точно открывались

import matplotlib.pyplot as plt
import pandas as pd


def plot_negotiation_results(nego_df):
    """
    📈 График: влияние скидки на прибыль
    """

    plt.figure()

    for supplier in nego_df["supplier"].unique():
        subset = nego_df[nego_df["supplier"] == supplier].sort_values("discount")

        plt.plot(
            subset["discount"] * 100,
            subset["profit"],
            marker='o',
            label=supplier.upper()
        )

    plt.xlabel("Скидка (%)")
    plt.ylabel("Прибыль")
    plt.title("📈 Влияние скидки на прибыль")

    plt.legend()
    plt.grid()

    plt.tight_layout()
    plt.show()


def plot_supplier_profit(stats_df):
    """
    📊 Прибыль по поставщикам
    """

    plt.figure()

    suppliers = stats_df.index.astype(str)
    profits = stats_df["profit"]

    plt.bar(suppliers, profits)

    plt.xlabel("Поставщик")
    plt.ylabel("Прибыль")
    plt.title("📊 Прибыль по поставщикам")

    plt.xticks(rotation=0)

    plt.tight_layout()
    plt.show()


def plot_top_sku(result_df, top_n=10):
    """
    🏆 ТОП SKU по прибыли
    """

    top = result_df.sort_values("profit", ascending=False).head(top_n)

    plt.figure()

    plt.bar(top["sku"].astype(int).astype(str), top["profit"])

    plt.xlabel("SKU")
    plt.ylabel("Прибыль")
    plt.title(f"🏆 ТОП {top_n} SKU по прибыли")

    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()


def plot_heatmap_suppliers(result_df):
    """
    💣 HEATMAP: какой поставщик лучший по SKU
    """

    pivot = result_df.pivot_table(
        index="sku",
        columns="supplier",
        values="profit",
        aggfunc="sum"
    )

    plt.figure()

    plt.imshow(pivot, aspect='auto')

    plt.colorbar()

    plt.xticks(range(len(pivot.columns)), pivot.columns)
    plt.yticks(range(len(pivot.index)), pivot.index.astype(int))

    plt.xlabel("Поставщик")
    plt.ylabel("SKU")
    plt.title("💣 Heatmap прибыли по SKU и поставщикам")

    plt.tight_layout()
    plt.show()