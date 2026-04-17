import pandas as pd


def supplier_stats(result_df):
    """
    Сводка по поставщикам
    """

    stats = result_df.groupby("supplier").agg({
        "revenue": "sum",
        "cost": "sum",
        "profit": "sum",
        "volume": "sum",
        "sku": "count"
    }).rename(columns={"sku": "sku_count"})

    stats["margin"] = stats["profit"] / stats["revenue"]

    return stats.sort_values("profit", ascending=False)


def sku_switch_analysis(result_df):
    """
    Где НЕ BBGR — это важно
    """

    non_bbgr = result_df[result_df["supplier"] != "bbgr"]

    return non_bbgr.sort_values("profit", ascending=False)


def profit_per_sku(result_df):
    """
    ТОП прибыльных SKU
    """

    return result_df.sort_values("profit", ascending=False)