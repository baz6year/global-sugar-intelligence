# AI Usage Log

## AI Tool
ChatGPT

## AI Assistance

| Task | AI assistance | Human verification / changes |
|---|---|---|
| Data inspection | Suggested Python profiling scripts. | Executed scripts and checked actual dataset statistics. |
| Data cleaning | Helped develop the cleaning workflow. | Ran the scripts and checked the output CSV files. |
| PostgreSQL design | Suggested relational tables and primary/foreign keys. | Created the tables and verified relationships in pgAdmin. |
| SQL queries | Generated analytical SQL queries. | Executed and checked all queries in PostgreSQL. |
| Data quality | Helped identify suspicious repeated country-year observations. | Investigated records and documented limitations. |

## AI Errors and Corrections

1. **Incorrect filename:** An initial script referenced `sugar_consumption_dataset.csv`. The actual file was `sugar_kaggle.csv`. The path was corrected.

2. **Incorrect column type:** The initial PostgreSQL staging schema used SMALLINT for binary fields, while CSV values were represented as 0.0 and 1.0. The staging columns were changed to DOUBLE PRECISION.

3. **Duplicate import:** The Kaggle staging table contained 20,000 rows instead of the expected 10,000. The table was cleared and the CSV was imported again.

## Human Responsibility

The team executed the code, checked database results, reviewed AI suggestions and made corrections when necessary.