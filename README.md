# Port of Colombo Container Analysis

## Live dashboard
[Open the interactive dashboard](https://chamudinanayakkara2004-rgb.github.io/colombo-port-analysis/)

## Goal
Explore monthly container throughput and forecast future volumes.

## Data
Central Bank of Sri Lanka Monthly Bulletin (source: Sri Lanka Ports Authority),
January 2020 to May 2026. Figures for 2025 and 2026 are provisional.

## Tools
Python, pandas, matplotlib, HTML, JavaScript

## Status
Complete: analysis, forecast test and interactive dashboard

![Monthly throughput](throughput.png)

## Early findings
- Monthly throughput hit its lowest point in this period in April 2020 (about 447,000 TEUs) and its highest in May 2026 (about 787,000 TEUs).
- Transshipment makes up most of the volume and drives most of the ups and downs.
- Domestic volume weakened during 2022 and early 2023.

These are patterns in the data; their causes have not been tested.

## Seasonality (2020-2025)
![Seasonality](seasonality.png)

- Seasonality is mild: monthly averages are within about 7% of the yearly average.
- November and May are the quietest months; June and December are slightly the busiest.
- Adjusted for month length, February is not a weak month.


## Forecast test (December 2025 to May 2026)
![Forecast test](forecast.png)

| Method | MAPE |
|---|---|
| Last month repeated | 15.4% |
| Average of last 6 months | 7.5% |
| Last year plus growth | 6.1% |

Last year plus growth had the lowest error but mostly forecast too low.

Limitations: this is a single six-month test on provisional data, and the method does not account for events such as shipping route disruptions.
