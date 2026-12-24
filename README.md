# Global Sugar Intelligence

## 1. Project Overview

Global Sugar Intelligence is a data mining and storage project that explores global sugar-related indicators using data from Kaggle and the World Health Organization (WHO).

The project combines data collection, cleaning, integration, database management, exploratory data analysis, machine learning, and interactive visualization.

## 2. Objectives

- Collect and integrate data from two independent sources.
- Clean and preprocess datasets using Python and Pandas.
- Design and implement a relational database using PostgreSQL.
- Explore sugar-related indicators through statistical analysis and visualization.
- Apply data mining techniques, including clustering and regression.
- Evaluate model performance and identify data quality limitations.
- Present results through an interactive dashboard.

## 3. Data Sources

### Source 1: Kaggle — Global Sugar Consumption Trends (1960–2023)

- Format: CSV
- Records: 10,000
- Countries: 12
- Years: 1960–2023
- Contains population, GDP, sugar consumption, diabetes prevalence, obesity rate, imports, exports, and other indicators.

Dataset: https://www.kaggle.com/datasets/ak0212/global-sugar-consumption-trends-19602023

### Source 2: WHO — Global Health Observatory

- Format: CSV
- Records: 174
- Year: 2019
- Indicator: Per capita availability of refined sugar (g/day).
- Contains country-level information on refined sugar availability.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib / Seaborn
- Scikit-learn
- PostgreSQL
- SQL
- Streamlit
- Git and GitHub

## 5. Project Structure

```text
global-sugar-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── database_documentation.md
│   ├── database_schema.png
│   ├── data_quality_report.md
│   └── ai_usage_log.md
│
├── src/
│   └── data/
│
├── sql/
│   └── analysis_queries.sql
│
├── README.md
└── requirements.txt
```

## 6. Data Engineering and Database

The datasets were inspected, cleaned, and prepared using Python and Pandas.

The PostgreSQL database includes three main tables:

- `countries` — country information.
- `kaggle_sugar_records` — Kaggle dataset records.
- `who_sugar_availability` — WHO sugar availability records.

Staging tables were used during data import.

Primary keys, foreign keys, and indexes were implemented to maintain database integrity and improve query performance.

Database contents:
- 174 countries
- 10,000 Kaggle records
- 174 WHO records

See [Database Documentation](docs/database_documentation.md) and [Database Schema](docs/database_schema.png).

## 7. Data Analysis and Mining

The project includes:

- Exploratory Data Analysis (EDA).
- Statistical summaries and visualizations.
- Clustering analysis.
- Regression analysis.
- Model evaluation.
- Data quality and leakage checks.

## 8. Interactive Dashboard

An interactive Streamlit dashboard provides access to the project's analytical results and visualizations.

## 9. Data Limitations

The Kaggle and WHO datasets use different indicators. WHO measures refined sugar availability in grams per day, while the exact unit and definition of the Kaggle sugar consumption indicator require verification.

Therefore, their values should not be interpreted as directly equivalent measurements.

The Kaggle dataset also contains repeated country-year observations and unusual population values. These limitations should be considered when interpreting analytical and machine learning results.

## 10. Team Project

This project was developed as part of the Data Mining and Storage course.

The team worked on data engineering, database development, exploratory analysis, machine learning, and dashboard implementation.

## 11. Repository

GitHub: https://github.com/baz6year/global-sugar-intelligence
