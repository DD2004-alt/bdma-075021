# Big Data Management & Analytics (BDMA)

**Daksh Dua · Roll number 075021**

This repository contains two individual MongoDB assignments. Each folder includes its own data, preparation scripts, queries, results and instructions.

| Assignment | Focus | Report |
| --- | --- | --- |
| [1. FitTrack](assignment1/) | Gym membership data modelling and validation | [One-page report](assignment1/FitTrack_075021.pdf) |
| [2. Bike sharing demand](assignment2/) | Peak demand and casual rider outreach | [One-page report](assignment2/BikeSharing_075021.pdf) |

## Assignment 1 · FitTrack

FitTrack links members, plans, membership terms and visits using synthetic data from Delhi, Noida and Gurugram. The analysis distinguishes purchases from people. The gym recorded **419 purchases** from 300 members, of whom **180 had active access** on 30 June 2026.

[Setup and data model](assignment1/README.md) · [Cleaning log](assignment1/audit.json) · [Queries](assignment1/queries.json) · [Results](assignment1/results.json)

## Assignment 2 · Bike sharing demand

Two aggregation pipelines analyse Capital Bikeshare rentals in Washington, DC during 2011–2012. Average hourly rentals peaked at **5 pm on working days** and **1 pm on weekends and holidays**. Casual rentals per day were **2.26 times as high** on weekends and holidays, suggesting a useful time to test membership offers.

The hourly and daily files summarise the same 3,292,679 rentals. Use them separately to avoid double-counting.

[Setup and analysis](assignment2/README.md) · [Validation log](assignment2/audit.json) · [Queries](assignment2/queries.json) · [Results](assignment2/results.json)

## Reproducing the results

Open a terminal in the relevant assignment folder. With Python 3.11+, MongoDB and mongosh installed and a local MongoDB server running, use the commands below. The prepared datasets are included. The preparation commands regenerate local files.

| Folder | Prepare data | Run MongoDB queries |
| --- | --- | --- |
| `assignment1/` | `python generate.py` | `mongosh --quiet --file run.js` |
| `assignment2/` | `python prepare.py` | `mongosh --quiet --file run.js` |

The scripts use separate demo databases and stop if their target collections already exist. Keep database credentials outside the repository.

## Data credits and AI disclosure

Assignment 1 uses synthetic records generated for coursework. Assignment 2 uses H. Fanaee-T (2013), [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The preparation script selects fields, converts types and creates document identifiers.

ChatGPT assisted with data preparation, MongoDB queries, validation, interpretation and documentation.
