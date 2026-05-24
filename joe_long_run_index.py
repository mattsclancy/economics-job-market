"""
Chart: JOE job postings indexed to 2017 = 100, spanning 1974-2024.
- Historical series (1974-2017): hand-digitized from Figure 2 of Cawley (2018),
  "A Guide and Advice for Economists on the U.S. Junior Academic Job Market."
  Source: Report of the Director of Job Openings for Economists, AER P&P,
  various years (Siegfried 2018).
- Modern series (2017-2024): Paul Goldsmith-Pinkham's JOE tracker
  (github.com/paulgp/joe-tracker), full academic-year totals deduplicated by jp_id.
Both series are indexed to their respective 2017 values = 100 and meet at that point.
Note: the ~2.5x level difference between sources reflects different counting
methodologies (AER P&P Director's count vs. scraped JOE Network listings).
"""

import pandas as pd
import glob
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from pathlib import Path

# ── Cawley (2018) Figure 2 hand-digitized values ───────────────────────────
# Calendar-year totals, rounded to nearest 50. Source: AER P&P Director reports.
cawley_raw = {
    1974: 1400,
    1975: 1800,
    1976: 2000,
    1977: 2000,
    1978: 2100,
    1979: 2000,
    1980: 1700,
    1981: 1700,
    1982: 1700,
    1983: 1700,
    1984: 1800,
    1985: 1800,
    1986: 1900,
    1987: 1800,
    1988: 2100,
    1989: 2000,
    1990: 2000,
    1991: 1800,
    1992: 1750,
    1993: 1800,
    1994: 1850,
    1995: 1900,
    1996: 2200,
    1997: 2500,
    1998: 2600,
    1999: 2200,
    2000: 2100,
    2001: 2200,
    2002: 2300,
    2003: 2400,
    2004: 2500,
    2005: 2600,
    2006: 2700,
    2007: 2800,
    2008: 2800,
    2009: 2500,
    2010: 2500,
    2011: 2700,
    2012: 2750,
    2013: 3000,
    2014: 3000,
    2015: 3200,
    2016: 3500,
    2017: 4000,
}
cawley = pd.Series(cawley_raw)

# ── Paul's GitHub data: full-year academic totals ─────────────────────────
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

paul_full = (
    combined[combined["acad_year"] <= 2025]
    .groupby("acad_year")["jp_id"].count()
)

# ── Index both to 2017 = 100 ───────────────────────────────────────────────
cawley_base = cawley[2017]
paul_base = paul_full[2017]

cawley_idx = cawley / cawley_base * 100
paul_idx = paul_full / paul_base * 100

print("Cawley index (2017=100):")
print(cawley_idx.to_string())
print(f"\nPaul index (2017=100, base={paul_base}):")
print(paul_idx.to_string())

# ── Plot ───────────────────────────────────────────────────────────────────
Path("output").mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(11, 6))

# Cawley series: 1974-2017 (ends at the base year)
ax.plot(
    cawley_idx.index, cawley_idx.values,
    color="#d7191c", lw=2.2, marker="o", ms=4,
    label="AER P&P Director's Report (Siegfried), 1974–2017",
)

# Paul series: 2017-2024 (starts at the base year)
paul_forward = paul_idx[paul_idx.index >= 2017]
ax.plot(
    paul_forward.index, paul_forward.values,
    color="#2c7bb6", lw=2.2, marker="o", ms=4,
    label="JOE tracker (Goldsmith-Pinkham), 2017–2024",
)

# COVID reference line
ax.axvline(x=2020, color="grey", lw=1.4, ls="--", alpha=0.5)
fig.tight_layout()
ax.text(
    2020.15, ax.get_ylim()[0] + 2,
    "COVID-19", fontsize=9, color="grey", rotation=90, va="bottom",
)
fig.text(
    0.5, -0.02,
    "Note: 2025 data runs Aug 2025–May 2026; Jun–Jul historically contribute fewer than 5 postings.",
    ha="center", fontsize=9, color="grey",
)

ax.axhline(y=100, color="black", lw=0.8, ls=":", alpha=0.4)

ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Index (2017 = 100)", fontsize=12)
ax.set_title(
    "Economics job market (JOE): positions advertised, 1974–2024 (2017 = 100)",
    fontsize=13, fontweight="bold",
)
ax.xaxis.set_major_locator(mticker.MultipleLocator(5))
ax.grid(axis="y", ls="--", alpha=0.4)
ax.legend(fontsize=9.5, framealpha=0.9)

fig.savefig("output/joe_long_run_index.png", dpi=150, bbox_inches="tight")
print("\nSaved output/joe_long_run_index.png")
