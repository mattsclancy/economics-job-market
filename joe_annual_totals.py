"""
Chart: Total JOE positions advertised per academic year, 2015–2025.
Academic year = year of August start (Aug Y – Jul Y+1).
2025 data runs Aug 2025–May 2026; Jun–Jul historically near zero.
Deduplicates by jp_id across files.
"""

import pandas as pd
import glob
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from pathlib import Path

# ── Load & deduplicate ──────────────────────────────────────────────────────
files = sorted(glob.glob("data/*.xlsx"))
dfs = []
for f in files:
    df = pd.read_excel(f, usecols=["jp_id", "Date_Active"])
    dfs.append(df)
combined = pd.concat(dfs, ignore_index=True).drop_duplicates(subset="jp_id")
combined["Date_Active"] = pd.to_datetime(combined["Date_Active"], errors="coerce")
combined = combined.dropna(subset=["Date_Active"])
combined["month"] = combined["Date_Active"].dt.month
combined["cal_year"] = combined["Date_Active"].dt.year
combined["acad_year"] = combined["cal_year"].where(combined["month"] >= 8, combined["cal_year"] - 1)

# ── Aggregate ───────────────────────────────────────────────────────────────
full_year = (
    combined[combined["acad_year"] <= 2025]
    .groupby("acad_year")["jp_id"].count()
    .rename("full_year")
)
print(full_year.to_string())

# ── Plot ────────────────────────────────────────────────────────────────────
Path("output").mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(11, 6))

ax.plot(
    full_year.index, full_year.values,
    color="#2c7bb6", lw=2.2, marker="o", ms=4,
)

ax.set_xlabel("Academic year start", fontsize=12)
ax.set_ylabel("Number of postings", fontsize=12)
ax.set_title("Economics job market (JOE): positions advertised per year", fontsize=13, fontweight="bold")

ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
ax.grid(axis="y", ls="--", alpha=0.4)

fig.tight_layout()
fig.text(
    0.5, -0.02,
    "Note: 2025 data runs Aug 2025–May 2026; Jun–Jul historically contribute fewer than 5 postings.",
    ha="center", fontsize=9, color="grey",
)
fig.savefig("output/joe_annual_totals.png", dpi=150, bbox_inches="tight")
print("\nSaved output/joe_annual_totals.png")
