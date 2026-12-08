"""Find and size the best subscription opportunity. Usage: python analysis.py"""
from math import ceil, sqrt
from pathlib import Path
from statistics import NormalDist

import duckdb
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
Z = NormalDist()


def users_per_group(base, lift, alpha=0.05, power=0.80):
    """Customers needed per group to detect an absolute lift (two-sided test)."""
    new, mean = base + lift, base + lift / 2
    a = Z.inv_cdf(1 - alpha / 2) * sqrt(2 * mean * (1 - mean))
    b = Z.inv_cdf(power) * sqrt(base * (1 - base) + new * (1 - new))
    return ceil(((a + b) / lift) ** 2)


def main():
    con = duckdb.connect()
    con.read_csv(str(ROOT / "data" / "subscriptions.csv")).create("subscriptions")
    sql = lambda name: (ROOT / "sql" / f"{name}.sql").read_text()
    con.execute(sql("01_journeys"))
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    res = {}
    for name in ("02_trial_outcome", "03_next_move", "04_basic_timing", "05_monthly_volume"):
        res[name] = con.execute(sql(name)).df()
        res[name].to_csv(out / f"{name}.csv", index=False)
        print(f"\n== {name}\n{res[name].to_string(index=False)}")

    base = float(res["04_basic_timing"].set_index("day").loc[60, "upgrade_rate"])
    per_month = float(res["05_monthly_volume"].iloc[0, 0])
    print(f"\n== Experiment size, baseline {base:.1%} upgraded by day 60")
    for lift in (0.05, 0.10, 0.15):
        n = users_per_group(base, lift)
        print(f"+{lift:.0%} points: {n} per group, {2 * n / per_month:.1f} months to enrol")

    t = res["04_basic_timing"]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    for col, label, color in [("upgrade_rate", "Upgraded", "#2a78d6"), ("cancel_rate", "Cancelled", "#898781")]:
        ax.plot([0, *t["day"]], [0, *(t[col] * 100)], "-o", color=color, lw=2, ms=8, label=label)
        ax.annotate(f"{label} {t[col].iloc[-1]:.1%}", (90, t[col].iloc[-1] * 100), xytext=(10, -3), textcoords="offset points")
    ax.set(xlim=(0, 112), ylim=(0, None), xlabel="Days since starting Basic", ylabel="% of Basic customers")
    ax.set_xticks([0, 30, 60, 90])
    ax.set_title("Basic customers upgrade far more often than they cancel", loc="left")
    ax.legend(frameon=False, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(out / "basic_customers.png", dpi=150)


if __name__ == "__main__":
    main()
