# Database Documentation

## 1. Database Overview

The project uses PostgreSQL as a relational database management system.

The database integrates two data sources:
- Kaggle: Global Sugar Consumption Trends (1960–2023).
- WHO: Per capita availability of refined sugar (g/day), 2019.

## 2. Database Tables

### countries
Stores country information shared by both datasets.

- Primary Key: `country_id`
- Unique field: `country_code`
- Other fields: `country_name`, `continent`, `region`

### kaggle_sugar_records
Stores the main Kaggle dataset.

- Primary Key: `record_id`
- Foreign Key: `country_id` references `countries(country_id)`
- Contains annual sugar consumption, economic, demographic and health-related indicators.

### who_sugar_availability
Stores WHO sugar availability indicators.

- Primary Key: `who_id`
- Foreign Key: `country_id` references `countries(country_id)`
- Contains indicator information, year and sugar availability in g/day.

### Staging Tables

Two staging tables were created for importing raw processed CSV files:
- `kaggle_sugar_staging`
- `who_sugar_staging`

## 3. Relationships

The database contains two one-to-many relationships:

1. `countries.country_id` → `kaggle_sugar_records.country_id`
2. `countries.country_id` → `who_sugar_availability.country_id`

## 4. Data Loading Results

| Table | Records |
|---|---:|
| countries | 174 |
| kaggle_sugar_staging | 10,000 |
| who_sugar_staging | 174 |
| kaggle_sugar_records | 10,000 |
| who_sugar_availability | 174 |

## 5. Data Integrity

SQL validation confirmed that all 10,000 Kaggle records and all 174 WHO records are linked to existing countries.

Unmatched records: 0.

## 6. Analytical SQL Queries

The database supports:
- Counting records by country.
- Calculating average sugar consumption by country.
- Analyzing yearly averages.
- Identifying countries with the highest WHO sugar availability.
- Comparing indicators from the two data sources.

## 7. Data Limitations

The Kaggle dataset contains multiple observations for the same country and year, with some implausible variations in demographic values. The original unit and exact meaning of some Kaggle indicators also require verification.

The WHO indicator measures refined sugar availability in g/day. It should not be treated as equivalent to the Kaggle per-capita sugar consumption indicator without confirming their definitions and units.