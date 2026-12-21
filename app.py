
from pathlib import Path

import pandas as pd
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Global Sugar Intelligence",
    page_icon="🍬",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    kaggle = pd.read_csv(DATA_DIR / "kaggle_sugar_cleaned.csv")
    who = pd.read_csv(DATA_DIR / "who_sugar_cleaned.csv")
    comparison = pd.read_csv(
        DATA_DIR / "sugar_source_comparison_2019.csv"
    )
    clusters = pd.read_csv(
        DATA_DIR / "kmeans_country_clusters.csv"
    )
    regression = pd.read_csv(
        DATA_DIR / "regression_model_comparison.csv"
    )
    predictions = pd.read_csv(
        DATA_DIR / "regression_test_predictions.csv"
    )

    return kaggle, who, comparison, clusters, regression, predictions


try:
    (
        kaggle_df,
        who_df,
        comparison_df,
        clusters_df,
        regression_df,
        predictions_df
    ) = load_data()

except Exception as error:
    st.error(f"Could not load project data: {error}")
    st.stop()


# --------------------------------------------------
# PREPARE DATA
# --------------------------------------------------

kaggle_df["Year"] = pd.to_numeric(
    kaggle_df["Year"], errors="coerce"
)

kaggle_df["Per_Capita_Sugar_Consumption"] = pd.to_numeric(
    kaggle_df["Per_Capita_Sugar_Consumption"],
    errors="coerce"
)

kaggle_df = kaggle_df.dropna(
    subset=["Country", "Year", "Per_Capita_Sugar_Consumption"]
)

country_year = (
    kaggle_df
    .groupby(["Country", "Year"], as_index=False)
    ["Per_Capita_Sugar_Consumption"]
    .median()
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🍬 Global Sugar Intelligence")

st.subheader(
    "Global Sugar Consumption Trends (1960–2023)"
)

st.write(
    "An interactive dashboard exploring sugar consumption "
    "patterns, country comparisons, clustering results, "
    "and regression model performance."
)

st.divider()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

countries = sorted(country_year["Country"].unique())

selected_country = st.sidebar.selectbox(
    "Select a country",
    ["All countries"] + countries
)

min_year = int(country_year["Year"].min())
max_year = int(country_year["Year"].max())

selected_years = st.sidebar.slider(
    "Select year range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

filtered_df = country_year[
    country_year["Year"].between(
        selected_years[0],
        selected_years[1]
    )
]

if selected_country != "All countries":
    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
        ]


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.header("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Countries",
    country_year["Country"].nunique()
)

col2.metric(
    "Years",
    f"{min_year}–{max_year}"
)

col3.metric(
    "Kaggle Records",
    f"{len(kaggle_df):,}"
)

col4.metric(
    "WHO Records",
    f"{len(who_df):,}"
)

st.divider()


# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Consumption Trends",
    "Country Comparison",
    "WHO Data",
    "K-Means Clustering",
    "Regression Models"
])


# --------------------------------------------------
# TAB 1: CONSUMPTION TRENDS
# --------------------------------------------------

with tab1:
    st.header("Sugar Consumption Over Time")

    if filtered_df.empty:
        st.warning("No data available for the selected filters.")
    else:
        yearly = (
            filtered_df
            .groupby("Year", as_index=True)
            ["Per_Capita_Sugar_Consumption"]
            .median()
        )

        st.line_chart(
            yearly,
            y="Per_Capita_Sugar_Consumption"
        )

        st.caption(
            "Values represent median per-capita sugar "
            "consumption for the selected records."
        )

        st.subheader("Filtered Data")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )


# --------------------------------------------------
# TAB 2: COUNTRY COMPARISON
# --------------------------------------------------

with tab2:
    st.header("Country Comparison")

    country_comparison = (
        country_year
        .groupby("Country", as_index=False)
        ["Per_Capita_Sugar_Consumption"]
        .median()
        .sort_values(
            "Per_Capita_Sugar_Consumption",
            ascending=False
        )
        .set_index("Country")
    )

    st.bar_chart(
        country_comparison,
        y="Per_Capita_Sugar_Consumption"
    )

    st.subheader("Continent Comparison")

    if "Continent" in kaggle_df.columns:
        continent_df = (
            kaggle_df
            .dropna(subset=["Continent"])
            .groupby(
                ["Continent", "Country", "Year"],
                as_index=False
            )["Per_Capita_Sugar_Consumption"]
            .median()
            .groupby("Continent")
            ["Per_Capita_Sugar_Consumption"]
            .median()
            .sort_values(ascending=False)
        )

        st.bar_chart(continent_df)

    else:
        st.info("Continent information is not available.")


# --------------------------------------------------
# TAB 3: WHO DATA
# --------------------------------------------------

with tab3:
    st.header("WHO Sugar Availability")

    who_value = "sugar_availability_g_day"

    if who_value in who_df.columns:
        who_df[who_value] = pd.to_numeric(
            who_df[who_value],
            errors="coerce"
        )

        who_valid = who_df.dropna(subset=[who_value])

        col1, col2 = st.columns(2)

        col1.metric(
            "WHO observations",
            len(who_valid)
        )

        col2.metric(
            "Median availability (g/day)",
            round(who_valid[who_value].median(), 2)
        )

        st.subheader("Sugar Availability Distribution")

        histogram = pd.cut(
            who_valid[who_value],
            bins=15
        ).value_counts().sort_index()

        histogram.index = histogram.index.astype(str)

        st.bar_chart(histogram)

        st.subheader("WHO Dataset")

        st.dataframe(
            who_valid,
            use_container_width=True
        )

        st.caption(
            "WHO sugar availability is a separate indicator "
            "and should not be interpreted as directly measured "
            "individual sugar consumption."
        )

    else:
        st.warning("WHO sugar availability column not found.")


# --------------------------------------------------
# TAB 4: K-MEANS CLUSTERING
# --------------------------------------------------

with tab4:
    st.header("K-Means Country Clustering")

    if "KMeans_Cluster" in clusters_df.columns:
        st.write(
            "Countries are grouped according to their "
            "standardized sugar-related and socioeconomic features."
        )

        cluster_counts = (
            clusters_df["KMeans_Cluster"]
            .value_counts()
            .sort_index()
        )

        st.subheader("Countries per Cluster")

        st.bar_chart(cluster_counts)

        st.subheader("Country Cluster Assignments")

        st.dataframe(
            clusters_df,
            use_container_width=True
        )

    else:
        st.warning("Cluster assignments are not available.")


# --------------------------------------------------
# TAB 5: REGRESSION MODELS
# --------------------------------------------------

with tab5:
    st.header("Regression Model Evaluation")

    st.write(
        "Regression models predict per-capita sugar consumption. "
        "Their performance is compared with a median baseline."
    )

    st.subheader("Model Comparison")

    st.dataframe(
        regression_df,
        use_container_width=True
    )

    if {"Model", "MAE", "RMSE", "R2"}.issubset(
            regression_df.columns
    ):
        st.subheader("MAE Comparison")
        st.bar_chart(regression_df.set_index("Model")["MAE"])

        st.subheader("RMSE Comparison")
        st.bar_chart(regression_df.set_index("Model")["RMSE"])

        st.subheader("R² Comparison")
        st.bar_chart(regression_df.set_index("Model")["R2"])

    st.subheader("Test Predictions")

    st.dataframe(
        predictions_df.head(30),
        use_container_width=True
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Global Sugar Intelligence | Data Mining and Storage Project"
)
