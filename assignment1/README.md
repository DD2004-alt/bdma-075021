# FitTrack | Gym membership management
**Daksh Dua · 075021 · BDMA Assignment 1**

[One-page report](FitTrack_075021.pdf) · [Sample documents](samples.json) · [Cleaning log](audit.json) · [Query commands](queries.json) · [Outputs](results.json)

How many people have access, which plans generate the highest sales value, and how does attendance vary by home city? The one-page report summarises the findings. The tables below document the model and fields.

## Relationships

| Parent | Child reference | Meaning |
| --- | --- | --- |
| members._id | terms.member | One member may purchase several terms. |
| plans._id | terms.plan | Many terms can share the same price and duration. |
| terms._id | visits.term | One term can cover zero or more daily visits. |

A member's profile is embedded because the city and age belong to that person. Separate terms and visits keep the history from growing inside the member document. Prices are fixed throughout the study.

## Field dictionary

Every field is required. Only age can be null. Dates represent calendar days at midnight UTC.

| Field | Type | Meaning and valid values |
| --- | --- | --- |
| _id in each collection | Integer | Positive unique identifier within that collection |
| members.profile | Object | Embedded demographic details |
| profile.city | String | Home city of Delhi, Gurugram or Noida |
| profile.age | Integer or null | Age in years, 18–65 or unknown |
| plans.days | Integer | 30, 90 or 180 days |
| plans.fee | Integer | INR 1,500, 3,900 or 6,900 respectively |
| terms.member and terms.plan | Integers | Existing member and plan IDs |
| terms.start and terms.end | Dates | First covered day and first excluded day, separated by the plan duration |
| visits.term | Integer | Existing term ID |
| visits.day | Date | Unique per term and day, within coverage and January–June 2026 |

For example, member 1 purchased plan 2 on 29 March. Term 1 covers that day through 26 June. Term 2 begins on 27 June. The exclusive end date prevents double counting on renewal day.

## Reproduce the analysis
From this directory with Python 3.11+ and a running local MongoDB server with mongosh installed, run these commands in order.

    python generate.py
    python verify.py
    mongosh --quiet --file run.js

Generation is optional. It recreates the raw and clean Extended JSON, samples, audit and commands using seed 75021. The fictional data is generated for coursework and may be shared with the assignment. The verifier recomputes all 11 expected outputs from clean.json. The shell script creates collections in gym_assignment1_075021_demo, loads clean records and checks queries in file order. It stops if collections already exist. Choose a fresh demo name for another run. To run on Atlas, open an authenticated mongosh session from this directory and use load("run.js"). Keep credentials outside the repository.

## Model and checks
A member embeds a profile. Each term references one member and one plan. Each visit points to a term, keeping attendance history separate. January–June 2026 data covers Delhi, Noida and Gurugram. Cleaning reduces 7,063 records to 7,056. The Atlas database gym_assignment1_075021 contains 300 members, 3 plans, 419 terms and 6,334 visits. Atlas checks found zero unmatched or out-of-term visits. The saved command results were obtained on MongoDB 7.0 and checked in Python. The shell wrapper was syntax checked separately.

## Findings
180 members held access on 30 June. The 180-day plan contributed INR 945,300 of INR 1,709,100 in list value. Noida residents logged 2,529 visits. Home city cannot identify branch usage, list value cannot establish collections, and simulated behaviour cannot predict actual demand.

AI disclosure — ChatGPT assisted with data generation, scripts, validation, analysis and report preparation.
