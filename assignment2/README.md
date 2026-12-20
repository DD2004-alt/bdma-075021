# Bike sharing demand | Daksh Dua · 075021
BDMA Assignment 2 · Washington, DC · 1 January 2011 to 31 December 2012

## Data and preparation
H. Fanaee-T (2013), [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original day.csv and hour.csv included. Changes in clean.json consist of field selection, renamed date, integer conversion and derived keys. No rows removed.

One daily document summarises the system for one date. One hourly document covers one reported clock hour. Match on date for checks only. Adding these collections together would double-count rides.

| Field | Type and interpretation |
|---|---|
| _id | Unique string, date for daily or date plus T and two-digit hour for hourly |
| date | ISO calendar date string from dteday |
| hr | Hourly only, integer 0 to 23 in local clock time |
| workingday | Integer 1 for working day, 0 for weekend or holiday |
| casual, registered | Nonnegative integer rentals by rider type, not unique people |
| cnt | Nonnegative integer total rentals, casual plus registered |

No retained field allows null. Source holiday flags are used to verify day classification. Validation found no missing cells, duplicate date or date-hour keys, broken links or daily count differences. Each of 731 days reconciled for both rider groups and totals. The 17,379 reported hours leave 165 gaps against a 24-hour grid. No zeros were imputed. Both files independently total 3,292,679 rentals.

## 1. When should operations prepare bikes?
Group all hourly observations by day type and clock hour. Divide total rentals by recorded observations for each hour, then rank within day type. All 24 hours are shown for each group. Working days peaked at 17:00 with 262,120 / 499 = 525.29 rentals per observed hour. Weekends and holidays peaked at 13:00 with 86,101 / 231 = 372.73. Schedule readiness checks before those periods. Obtain station inventory and trip origins before choosing routes. Missing hours may affect rankings.

## 2. When should marketing test a casual-rider offer?
Group daily casual rentals by day type, dividing by the number of days to allow for unequal exposure. Weekends and holidays averaged 316,732 / 231 = 1,371.13 casual rentals against 303,285 / 500 = 606.57 on working days. Test a membership invitation on high-volume non-working days and compare sign-ups per exposure with a control group. The 2.26-fold difference measures rental volume. It cannot establish conversion, unique reach or a causal effect. Weather, season and changes since 2012 limit generalisation.

## Reproduction
From this directory run python prepare.py with Python 3.11 or later. It rebuilds clean.json, audit.json and queries.json. Run mongosh --quiet --file run.js against a running local MongoDB server with a fresh demo database. Compare output with results.json. The two pipelines were executed locally on MongoDB 7.0. The shell wrapper was syntax checked separately. The prepared data and outputs are included.

AI disclosure — ChatGPT assisted with data sourcing, validation, queries and interpretation.

## Submission files
[One-page report](BikeSharing_075021.pdf) · [Validation log](audit.json) · [Pipelines](queries.json) · [Results](results.json)

The live database is bdma_a2_075021. From an authenticated mongosh session with read access, use load("check_atlas.js") from this folder to compare both collections to the saved results. This script makes no writes. The local demo uses a different database. Never commit an Atlas URI or password.

Each pipeline groups first to calculate counts, sums and means from individual observations. Sorting follows grouping to rank means within each day type. Every hourly group contains at least 222 observations, so all hours are shown without a volume cutoff. These are system totals across stations. Daily and hourly values describe the same rentals.
