from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Society Power Dashboard")


@st.cache_data
def load_data():
    path = Path(__file__).parent / "society_power.csv"
    return pd.read_csv(path, parse_dates=["month"])


df = load_data()

block_colors = {"A": "#1f77b4", "B": "#ff7f0e", "C": "#2ca02c", "D": "#d62728"}
labels = {
    "month": "Month",
    "block": "Block",
    "units_kwh": "Units (kWh)",
    "bill_inr": "Bill (Rs)",
}

# ---------- Plotly line chart ----------
st.subheader("Monthly usage by block")
column = st.selectbox("Column", ["units_kwh", "bill_inr"])
block_choice = st.radio("Show", ["All", "A", "B", "C", "D"], horizontal=True)

if block_choice == "All":
    data = df
else:
    data = df[df["block"] == block_choice]

fig_line = px.line(
    data, x="month", y=column, color="block",
    title="Monthly " + labels[column] + " by block",
    labels=labels, color_discrete_map=block_colors,
    hover_data={"block": True, "month": True, column: True},
)
st.plotly_chart(fig_line)

# ---------- Plotly bar chart, highest to lowest ----------
st.subheader("Total units per block (sorted)")
totals = df.groupby("block")["units_kwh"].sum().sort_values(ascending=False).reset_index()

fig_bar = px.bar(
    totals, x="block", y="units_kwh", color="block",
    title="Total units per block over 24 months",
    labels=labels, color_discrete_map=block_colors,
    category_orders={"block": list(totals["block"])},
)
st.plotly_chart(fig_bar)

# ---------- Native charts ----------
st.subheader("Total units per block (native bar chart)")
st.bar_chart(df.groupby("block")["units_kwh"].sum())

st.subheader("Society-wide units per month (native area chart)")
st.area_chart(df.groupby("month")["units_kwh"].sum())
