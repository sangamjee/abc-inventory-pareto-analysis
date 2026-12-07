"""
ABC Inventory Classification & Pareto Analysis
----------------------------------------------
Performs automated data validation (duplicate detection, negative stock audit,
price outlier handling), computes ABC SKU segmentation, and exports a dual-axis
Pareto (80/20) visualization.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick


def run_abc_analysis(csv_path: str = "inventory_raw.csv") -> pd.DataFrame:
    df_raw = pd.read_csv(csv_path)
    print(f"Loaded {len(df_raw)} raw records.")

    # 1. Data Quality Audit & Remediation
    df = df_raw.drop_duplicates(subset=["SKU_ID"], keep="first").copy()
    print(f"Removed {len(df_raw) - len(df)} duplicate SKU row(s).")

    neg_mask = df["Current_Stock"] < 0
    print(f"Flagged {neg_mask.sum()} negative stock record(s) -> reset to 0.")
    df.loc[neg_mask, "Current_Stock"] = 0

    outlier_mask = df["Unit_Cost_INR"] > 20000
    print(f"Flagged {outlier_mask.sum()} unit cost outlier(s) -> imputed with category median.")
    cat_medians = df.loc[~outlier_mask].groupby("Category")["Unit_Cost_INR"].median()
    for idx in df[outlier_mask].index:
        df.loc[idx, "Unit_Cost_INR"] = round(cat_medians[df.loc[idx, "Category"]], 2)

    # 2. ABC Computation
    df["Annual_Usage_Value"] = (df["Annual_Units_Sold"] * df["Unit_Cost_INR"]).round(2)
    df = df.sort_values("Annual_Usage_Value", ascending=False).reset_index(drop=True)
    total_value = df["Annual_Usage_Value"].sum()
    df["Value_Share"] = df["Annual_Usage_Value"] / total_value
    df["Cumulative_Share"] = df["Value_Share"].cumsum()
    df["ABC_Class"] = np.where(
        df["Cumulative_Share"] <= 0.80, "A",
        np.where(df["Cumulative_Share"] <= 0.95, "B", "C")
    )

    summary = df.groupby("ABC_Class").agg(
        SKU_Count=("SKU_ID", "count"),
        Annual_Value_INR=("Annual_Usage_Value", "sum")
    ).reindex(["A", "B", "C"])
    summary["SKU_%"] = (summary["SKU_Count"] / len(df) * 100).round(1)
    summary["Value_%"] = (summary["Annual_Value_INR"] / total_value * 100).round(1)
    print("\nABC Classification Summary:")
    print(summary)

    # 3. Export Dual-Axis Pareto Chart
    fig, ax1 = plt.subplots(figsize=(11, 5.8), dpi=300)
    x_idx = np.arange(1, len(df) + 1)
    colors = df["ABC_Class"].map({"A": "#1B365D", "B": "#4A7C9B", "C": "#B8C6D4"}).tolist()

    ax1.bar(x_idx, df["Annual_Usage_Value"] / 1e5, color=colors, width=0.85, alpha=0.9)
    ax1.set_xlabel("SKUs Ranked by Annual Usage Value (Highest to Lowest)", fontweight="bold")
    ax1.set_ylabel("Annual Usage Value (INR Lakhs)", fontweight="bold", color="#1B365D")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)

    ax2 = ax1.twinx()
    ax2.plot(x_idx, df["Cumulative_Share"] * 100, color="#C84B31", linewidth=2.4)
    ax2.set_ylabel("Cumulative Annual Value (%)", fontweight="bold", color="#C84B31")
    ax2.set_ylim(0, 105)
    ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax2.spines["top"].set_visible(False)

    ax2.axhline(80, color="#2E7D32", linestyle="--", linewidth=1.2)
    ax2.axhline(95, color="#D97706", linestyle="--", linewidth=1.2)

    plt.title("ABC Inventory Classification — Pareto (80/20) Curve", fontweight="bold", pad=14)
    fig.tight_layout()
    plt.savefig("pareto_curve.png", dpi=300)
    plt.close()
    print("\nSaved pareto_curve.png successfully.")
    return df


if __name__ == "__main__":
    run_abc_analysis()
