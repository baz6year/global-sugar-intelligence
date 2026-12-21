# Global Sugar Intelligence
## Data Mining and Storage Project — Final Report

### 1. Introduction
Describe the project objective: analyzing global sugar consumption trends, comparing countries, identifying patterns, and evaluating machine learning models.

### 2. Data Sources
- Kaggle: Global Sugar Consumption Trends (1960–2023).
- WHO: Per capita availability of refined sugar (2019).

Describe the datasets, their sizes, features, and limitations. Explain that WHO sugar availability and Kaggle sugar consumption are different indicators and should not be treated as identical measurements.

### 3. Data Preparation
Describe data loading, cleaning, missing-value checks, duplicate checks, data type validation, and preparation of datasets for analysis.

### 4. Exploratory Data Analysis
Present the main findings from the exploratory analysis:
- Dataset dimensions and time coverage.
- Country and year coverage.
- Missing values and duplicate records.
- Identified data quality issues.

### 5. Data Visualization
Describe the dashboard visualizations:
- Sugar consumption trends over time.
- Country comparison.
- Continent comparison.
- WHO sugar availability distribution.

### 6. K-Means Clustering
Explain:
- Clustering objective.
- Features used.
- Data standardization.
- Number of clusters.
- Baseline comparison.
- Main findings and limitations.

### 7. Regression Models
Describe the prediction target and input features.

Models:
- Median baseline.
- Linear Regression.
- Random Forest Regressor.

Evaluation metrics:
- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- R² score.

Include the actual evaluation results from the regression notebook and explain which model performed best.

### 8. Model Evaluation and Data Leakage Prevention
Describe the train-test split, feature selection, preprocessing, and steps taken to prevent data leakage. Discuss the limitations of the evaluation.

### 9. Database and SQL
Describe the PostgreSQL database structure, tables, relationships, schema diagram, and analytical SQL queries.

### 10. Streamlit Dashboard
Describe the dashboard features, interactive filters, visualizations, clustering results, and regression evaluation.

### 11. Limitations
Discuss dataset quality, limited country coverage, differences between data source indicators, and limitations of the predictive models.

### 12. Conclusion
Summarize the project results and the value of combining data engineering, exploratory analysis, machine learning, and interactive visualization.

### 13. References
- Kaggle — Global Sugar Consumption Trends: https://www.kaggle.com/datasets/ak0212/global-sugar-consumption-trends-19602023
- World Health Organization (WHO) — include the exact dataset or indicator URL used by the team.
- 