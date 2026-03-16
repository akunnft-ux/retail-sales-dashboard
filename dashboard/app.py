import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, inspect
import plotly.express as px
import os
import time

st.set_page_config(layout="wide")

DB_URL = os.getenv("DB_URL")
engine = create_engine(DB_URL)

# ==========================
# WAIT UNTIL TABLE EXISTS
# ==========================
st.write("🔄 Checking database...")

for i in range(15):
    try:
        inspector = inspect(engine)
        if "sales" in inspector.get_table_names():
            st.success("✅ Database ready")
            break
        else:
            st.warning("Waiting for table 'sales'...")
            time.sleep(3)
    except:
        time.sleep(3)

# Load Data
df = pd.read_sql("SELECT * FROM sales", engine)

st.title("🏬 Retail Sales Dashboard")

# ==========================
# SIDEBAR FILTER
# ==========================
stores = st.sidebar.multiselect(
    "Select Store",
    df["store"].unique(),
    default=df["store"].unique()
)

df = df[df["store"].isin(stores)]

# ==========================
# KPI SECTION
# ==========================
total_sales = df["weekly_sales"].sum()
avg_sales = df["weekly_sales"].mean()
max_store = df.groupby("store")["weekly_sales"].sum().idxmax()

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Average Weekly Sales", f"${avg_sales:,.0f}")
col3.metric("Top Store", f"Store {max_store}")

# ==========================
# TREND CHART
# ==========================
st.subheader("📈 Weekly Sales Trend")

trend = df.groupby("date")["weekly_sales"].sum().reset_index()

fig_trend = px.line(
    trend,
    x="date",
    y="weekly_sales",
    markers=True
)

st.plotly_chart(fig_trend, use_container_width=True)

# ==========================
# HOLIDAY IMPACT
# ==========================
st.subheader("🎄 Holiday Impact")

holiday_avg = df[df["holiday_flag"] == 1]["weekly_sales"].mean()
nonholiday_avg = df[df["holiday_flag"] == 0]["weekly_sales"].mean()

holiday_df = df.groupby("holiday_flag")["weekly_sales"].mean().reset_index()

fig_holiday = px.bar(
    holiday_df,
    x="holiday_flag",
    y="weekly_sales"
)

st.plotly_chart(fig_holiday, use_container_width=True)

# ==========================
# AUTOMATED INSIGHTS
# ==========================
st.header("🤖 Automated Insights")

insights = []

# Holiday insight
if holiday_avg > nonholiday_avg:
    diff = ((holiday_avg - nonholiday_avg) / nonholiday_avg) * 100
    insights.append(f"Holiday meningkatkan sales sebesar {diff:.2f}%.")
else:
    insights.append("Holiday tidak memberikan peningkatan signifikan.")

# Top Store insight
store_sales = df.groupby("store")["weekly_sales"].sum()
top_store = store_sales.idxmax()
top_value = store_sales.max()

insights.append(
    f"Store {top_store} adalah top performer dengan total sales ${top_value:,.0f}."
)

# Recent 4 weeks trend
recent = trend.sort_values("date").tail(4)
trend_diff = recent["weekly_sales"].iloc[-1] - recent["weekly_sales"].iloc[0]

if trend_diff > 0:
    insights.append("Dalam 4 minggu terakhir, sales menunjukkan tren kenaikan.")
else:
    insights.append("Dalam 4 minggu terakhir, sales menunjukkan tren penurunan.")

# Correlation insight
corr = df[["weekly_sales", "fuel_price", "cpi", "unemployment"]].corr()
unemp_corr = corr.loc["weekly_sales", "unemployment"]

if abs(unemp_corr) > 0.3:
    direction = "negatif" if unemp_corr < 0 else "positif"
    insights.append(
        f"Terdapat korelasi {direction} ({unemp_corr:.2f}) antara sales dan unemployment."
    )

for insight in insights:
    st.markdown(f"- {insight}")
