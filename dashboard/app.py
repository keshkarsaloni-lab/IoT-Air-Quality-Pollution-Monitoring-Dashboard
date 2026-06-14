import sys
import os

import streamlit as st
import pandas as pd
import plotly.express as px

# Add src folder to Python path
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "src"
        )
    )
)

from report_generator import (
    generate_report,
    pollution_summary
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title(
    "🌍 IoT Air Quality Monitoring Dashboard"
)

st.write(
    "Real-Time Air Quality & Pollution Monitoring System"
)

# --------------------------------------------------
# REFRESH BUTTON
# --------------------------------------------------

if st.button(
    "🔄 Refresh Dashboard"
):
    st.rerun()

# --------------------------------------------------
# LOAD CSV
# --------------------------------------------------

try:

    df = pd.read_csv(
        "data/air_quality_data.csv"
    )

except Exception as e:

    st.error(
        f"Error loading data: {e}"
    )

    st.stop()

# --------------------------------------------------
# LATEST DATA
# --------------------------------------------------

latest = df.iloc[-1]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "AQI",
        latest["aqi"]
    )

with col2:
    st.metric(
        "Temperature",
        f"{latest['temperature']} °C"
    )

with col3:
    st.metric(
        "Humidity",
        f"{latest['humidity']} %"
    )

with col4:
    st.metric(
        "Gas Level",
        latest["gas_level"]
    )

# --------------------------------------------------
# AQI STATUS
# --------------------------------------------------

if latest["aqi"] <= 50:
    status = "Good"

elif latest["aqi"] <= 100:
    status = "Moderate"

elif latest["aqi"] <= 200:
    status = "Poor"

elif latest["aqi"] <= 300:
    status = "Very Poor"

else:
    status = "Hazardous"

st.subheader(
    f"Air Quality Status: {status}"
)

# --------------------------------------------------
# ALERTS
# --------------------------------------------------

if latest["aqi"] > 300:

    st.error(
        "🚨 Hazardous Air Quality Detected!"
    )

elif latest["aqi"] > 200:

    st.warning(
        "⚠️ High Pollution Level!"
    )

else:

    st.success(
        "✅ Air Quality Acceptable"
    )

# --------------------------------------------------
# LAST UPDATE
# --------------------------------------------------

st.caption(
    f"Last Updated: {latest['timestamp']}"
)

# --------------------------------------------------
# AQI CHART
# --------------------------------------------------

st.subheader(
    "AQI Trend"
)

st.line_chart(
    df["aqi"]
)

# --------------------------------------------------
# TEMPERATURE CHART
# --------------------------------------------------

st.subheader(
    "Temperature Trend"
)

st.line_chart(
    df["temperature"]
)

# --------------------------------------------------
# HUMIDITY CHART
# --------------------------------------------------

st.subheader(
    "Humidity Trend"
)

st.line_chart(
    df["humidity"]
)

# --------------------------------------------------
# STATISTICS
# --------------------------------------------------

st.subheader(
    "Statistics Summary"
)

report = generate_report()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average AQI",
        report["average_aqi"]
    )

with col2:
    st.metric(
        "Maximum AQI",
        report["maximum_aqi"]
    )

with col3:
    st.metric(
        "Minimum AQI",
        report["minimum_aqi"]
    )

# --------------------------------------------------
# POLLUTION SUMMARY
# --------------------------------------------------

summary = pollution_summary(df)

summary_df = pd.DataFrame(
    {
        "Category":
        list(summary.keys()),

        "Count":
        list(summary.values())
    }
)

# --------------------------------------------------
# PIE CHART
# --------------------------------------------------

st.subheader(
    "Pollution Distribution"
)

fig = px.pie(
    summary_df,
    names="Category",
    values="Count",
    title="AQI Category Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------------------------------------
# SUMMARY TABLE
# --------------------------------------------------

st.subheader(
    "Pollution Category Summary"
)

st.dataframe(
    summary_df
)

# --------------------------------------------------
# HISTORICAL DATA
# --------------------------------------------------

st.subheader(
    "Historical Data"
)

st.dataframe(
    df
)

# --------------------------------------------------
# DOWNLOAD REPORT
# --------------------------------------------------

try:

    with open(
        "reports/summary_report.txt",
        "r",
        encoding="utf-8"
    ) as file:

        report_content = file.read()

    st.download_button(
        label="📥 Download Report",
        data=report_content,
        file_name="summary_report.txt",
        mime="text/plain"
    )

except FileNotFoundError:

    st.warning(
        "Generate report first using report_generator.py"
    )