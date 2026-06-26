import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(page_title="Bank Sentiment Dashboard", layout="wide")

st.title("🏦 Bank Sentiment Analysis Dashboard")
st.write("Explore sentiment drivers, categories, and reasons behind classification")

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "classified_dataset.csv"


# ----------------------------
# Load Data
# ----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    return df

df = load_data()

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("Filters")

drivers = st.sidebar.multiselect(
    "Select Driver",
    options=df["Driver"].unique(),
    default=df["Driver"].unique()
)

filtered_df = df[df["Driver"].isin(drivers)]

# ----------------------------
# KPI Metrics
# ----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered_df))
col2.metric("Unique Drivers", filtered_df["Driver"].nunique())
col3.metric("Most Common Driver", filtered_df["Driver"].mode()[0])

# ----------------------------
# Charts
# ----------------------------

st.subheader("📊 Driver Distribution")

driver_counts = filtered_df["Driver"].value_counts().reset_index()
driver_counts.columns = ["Driver", "Count"]

fig = px.bar(driver_counts, x="Driver", y="Count", color="Driver")
st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Data Table
# ----------------------------

st.subheader("📄 Classified Dataset")

st.dataframe(filtered_df, use_container_width=True)

# ----------------------------
# Reason Explorer
# ----------------------------

st.subheader("🔍 Reason Explorer")

selected_driver = st.selectbox("Pick a Driver to inspect reasons", df["Driver"].unique())

reason_df = df[df["Driver"] == selected_driver][["Reason"]].dropna()

st.write(reason_df.head(10))