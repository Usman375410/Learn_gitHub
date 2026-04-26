import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from ydata_profiling import ProfileReport
from streamlit.components.v1 import html

st.set_page_config(page_title="Auto Data Analyst App", layout="wide")

# Custom styling
st.markdown("""
<style>
body {background-color: #0f172a; color: white;}
h1, h2, h3 {color: #38bdf8;}
.stButton>button {background-color: #38bdf8; color: black;}
</style>
""", unsafe_allow_html=True)

st.title("🚀 Auto Data Analysis & Cleaning App")

# File upload
uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    # Load data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("📊 Raw Data")
    st.dataframe(df.head())

    # Cleaning
    st.subheader("🧹 Cleaning Data")
    df_clean = df.copy()

    # Fill missing values
    num_cols = df_clean.select_dtypes(include=['int64','float64']).columns
    cat_cols = df_clean.select_dtypes(include=['object']).columns

    df_clean[num_cols] = df_clean[num_cols].fillna(df_clean[num_cols].mean())
    if len(cat_cols) > 0:
        df_clean[cat_cols] = df_clean[cat_cols].fillna(df_clean[cat_cols].mode().iloc[0])

    df_clean.drop_duplicates(inplace=True)

    st.success("Data Cleaned Successfully ✅")

    st.subheader("📊 Clean Data Preview")
    st.dataframe(df_clean.head())

    # Visualization
    st.subheader("📈 Visualization")
    col = st.selectbox("Select column", df_clean.columns)

    fig, ax = plt.subplots()
    sns.histplot(df_clean[col], ax=ax)
    st.pyplot(fig)

    # Correlation heatmap
    st.subheader("🔥 Correlation Heatmap")
    fig2, ax2 = plt.subplots()
    sns.heatmap(df_clean.corr(), annot=True, ax=ax2)
    st.pyplot(fig2)

    # YData Profiling
    st.subheader("📑 Auto EDA Report")
    if st.button("Generate Full Report"):
        profile = ProfileReport(df_clean, minimal=True)
        html(profile.to_html(), height=800)

    # Download cleaned data
    st.subheader("⬇ Download Clean Data")
    csv = df_clean.to_csv(index=False).encode('utf-8')
    st.download_button("Download CSV", csv, "clean_data.csv", "text/csv")

else:
    st.info("Please upload a file to start analysis")
