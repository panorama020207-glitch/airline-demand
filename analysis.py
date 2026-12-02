"""Reproduce the two analyses from the included Eurostat data."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

root = Path(__file__).resolve().parent
figures = root / "figures"
figures.mkdir(exist_ok=True)
data = pd.read_csv(root / "data/monthly_passengers.csv", parse_dates=["month"])
airports = ["Brussels", "Charleroi"]
months = pd.date_range("2015-01-01", "2025-12-01", freq="MS")
counts = data.pivot(index="month", columns="airport", values="passengers")
assert counts.index.equals(months) and set(counts.columns) == set(airports)
assert counts.notna().all().all() and counts.ge(0).all().all()
data["year"] = data.month.dt.year
data["days"] = data.month.dt.days_in_month
annual = data.groupby(["year", "airport"])[["passengers", "days"]].sum()

# Compare each airport with its own calendar-year total in 2019.
totals = annual.passengers.unstack()
recovery = 100 * totals / totals.loc[2019]

# Use daily averages so July and August's 31-day lengths do not inflate the peak.
summer = data[data.month.dt.month.isin([7, 8])]
summer = summer.groupby(["year", "airport"])[["passengers", "days"]].sum()
ratio = ((summer.passengers / summer.days) / (annual.passengers / annual.days)).unstack()
periods = {"2015–2019": (2015, 2019), "2023–2025": (2023, 2025)}
premium = (ratio - 1) * 100
means = pd.DataFrame({name: premium.loc[start:end].mean()
                      for name, (start, end) in periods.items()}).T
print("Annual passengers\n", totals)
print("Recovery index\n", recovery.round(1))
print("Mean summer premium (%)\n", means.round(1))

colors = {"Brussels": "#005e72", "Charleroi": "#ac491f"}
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.axisbelow": True, "font.size": 11})

def export(fig, name):
    for extension in ("png", "pdf"):
        fig.savefig(figures / f"{name}.{extension}", dpi=170, bbox_inches="tight")
    plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
ax.axhline(100, ls="--", color="#6a6d70", lw=1)
for airport in airports:
    ax.plot(recovery.index, recovery[airport], marker="o", label=airport, color=colors[airport])
ax.set(ylabel="Passenger index (2019 = 100)", xlabel="Year", ylim=(0, None))
ax.set_xticks(recovery.index[::2])
ax.grid(axis="y", alpha=.2)
ax.legend(frameon=False)
export(fig, "recovery")

fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
means[airports].plot.bar(ax=ax, rot=0, color=[colors[a] for a in airports], width=.68)
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
ax.set(ylabel="Summer daily traffic above annual average (%)", xlabel="Period")
ax.set_ylim(0, means.max().max() * 1.25)
ax.legend(frameon=False, loc="upper center", ncol=2)
ax.grid(axis="y", alpha=.2)
export(fig, "summer")
