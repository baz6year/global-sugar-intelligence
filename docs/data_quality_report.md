
# Data Quality Report

## Dataset
Global Sugar Consumption Trends 1960–2023

## Dataset Overview
- Total records: 10,000
- Countries: 12
- Years: 1960–2023
- Exact duplicate rows: 0

## Missing Values
- Gov_Tax: 531 missing values
- Education_Campaign: 520 missing values

## Data Quality Issues

1. Multiple records exist for each country-year combination.
2. Population values vary substantially within the same country and year.
3. Several numerical columns contain 10,000 unique values.
4. Climate_Conditions contains five encoded categories.
5. Gov_Tax and Education_Campaign contain missing values.

## Preliminary Assessment

The dataset shows signs of synthetic or artificially generated
observations. Its values should not automatically be interpreted
as verified historical statistics.

Further validation is required before aggregation and modeling.

## WHO Dataset

- Records: 174
- Indicator: Per capita availability of refined sugar (g/day)
- Year: 2019
- Countries: 174

The WHO indicator measures refined sugar availability,
which is not necessarily equivalent to sugar consumption
in the Kaggle dataset.
