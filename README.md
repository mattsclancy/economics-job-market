# Economics Job Market: JOE Postings 1974–2025

Charts and code for [The Economics Job Market Since 1974](https://mattsclancy.github.io/2026/05/24/economics-job-market.html), published at mattsclancy.github.io.

## Charts

**`joe_annual_totals.py`** — Full-year JOE postings per academic year, 2015–2025.

**`joe_long_run_index.py`** — Long-run indexed chart (2017 = 100) splicing two sources: hand-digitized Cawley (2018) Figure 2 data for 1974–2017 and Goldsmith-Pinkham's JOE tracker for 2017–2025.

## Data

`data/` contains Excel files from [paulgp/joe-tracker](https://github.com/paulgp/joe-tracker), one per academic year (August–July), plus a merged file for 2025 assembled from multiple JOE Network exports.

| File | Academic year | Source |
|---|---|---|
| `joe_resultset_10.xlsx` | 2015–16 | paulgp/joe-tracker |
| `joe_resultset_9.xlsx` | 2016–17 | paulgp/joe-tracker |
| `joe_resultset_8.xlsx` | 2017–18 | paulgp/joe-tracker |
| `joe_resultset_7.xlsx` | 2018–19 | paulgp/joe-tracker |
| `joe_resultset_6.xlsx` | 2019–20 | paulgp/joe-tracker |
| `joe_resultset_5.xlsx` | 2020–21 | paulgp/joe-tracker |
| `joe_resultset_4.xlsx` | 2021–22 | paulgp/joe-tracker |
| `joe_resultset_3.xlsx` | 2022–23 | paulgp/joe-tracker |
| `joe_resultset_2.xlsx` | 2023–24 | paulgp/joe-tracker |
| `joe_resultset_1.xlsx` | 2024–25 | paulgp/joe-tracker |
| `joe_resultset_acad2025.xlsx` | 2025–26 | JOE Network exports (merged) |

The 2025 file merges three JOE Network exports covering August 2025–May 2026 and is deduplicated by `jp_id`. June and July historically contribute fewer than five postings.

## Usage

```bash
pip install pandas matplotlib openpyxl
python joe_annual_totals.py    # outputs output/joe_annual_totals.png
python joe_long_run_index.py   # outputs output/joe_long_run_index.png
```

## Sources

- Cawley, J. (2018). "A Guide and Advice for Economists on the U.S. Junior Academic Job Market." *Journal of Economic Perspectives*, various editions. Figure 2 data originally from Siegfried (2018), Report of the Director of JOE, *AER P&P*.
- Goldsmith-Pinkham, P. JOE tracker. https://github.com/paulgp/joe-tracker
