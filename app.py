import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Weather Forecast UI", layout="wide")

st.title("🌦️ Weather Forecast Dashboard")

# Upload files
st.sidebar.header("Upload Excel Files")
loc_file = st.sidebar.file_uploader("Upload Location.xlsx", type=["xlsx"])
weather_file = st.sidebar.file_uploader("Upload Weather.xlsx", type=["xlsx"])

if loc_file and weather_file:
    # Read data
    df1 = pd.read_excel(loc_file)
    df2 = pd.read_excel(weather_file)

    st.success("Files uploaded successfully!")

    # Merge data
    df = pd.merge(df1, df2, on="last_updated_epoch", how="outer")

    st.subheader("📊 Merged Data")
    st.dataframe(df)

    # Drop unnecessary columns
    drop_cols = [
        "wind_kph","wind_degree","pressure_in","precip_in",
        "feels_like_fahrenheit","feels_like_celsius",
        "visibility_miles","gust_kph"
    ]

    df3 = df.drop(columns=drop_cols, errors="ignore")

    st.subheader("🧹 Cleaned Data")
    st.dataframe(df3)

    # Date features
    if "date" in df3.columns:
        df3["date"] = pd.to_datetime(df3["date"])
        df3["month"] = df3["date"].dt.month
        df3["year"] = df3["date"].dt.year

    # Column selection for plot
    st.subheader("📈 Visualization")
    numeric_cols = df3.select_dtypes(include="number").columns.tolist()

    if numeric_cols:
        col = st.selectbox("Select column to plot", numeric_cols)

        fig, ax = plt.subplots()
        ax.plot(df3[col])
        ax.set_title(f"{col} Trend")
        ax.set_xlabel("Index")
        ax.set_ylabel(col)

        st.pyplot(fig)
    else:
        st.warning("No numeric columns available for plotting")

else:
    st.info("👈 Please upload both Excel files to continue")
