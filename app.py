"""Public dashboard demonstration using fictional ticket counts only."""

import random

import pandas as pd
import streamlit as st


st.set_page_config(page_title="Ticket dashboard", layout="wide")
st.title("Ticket dashboard")
st.caption("Demonstration with fictional ticket counts")


@st.cache_data
def sample_counts() -> pd.DataFrame:
    rng = random.Random(42)
    categories = ["Connectivity", "Slow service", "Equipment", "Other"]
    areas = ["North", "South", "East", "West"]
    return pd.DataFrame(
        [(day, category, area, rng.randint(1, 18))
         for day in pd.date_range("2025-11-01", "2026-10-31")
         for category in categories for area in areas],
        columns=["date", "category", "area", "tickets"],
    )


data = sample_counts()
st.sidebar.header("Filters")
dates = st.sidebar.date_input(
    "Date range", value=(data.date.min().date(), data.date.max().date()),
    min_value=data.date.min().date(), max_value=data.date.max().date(),
)
categories = sorted(data.category.unique())
areas = sorted(data.area.unique())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)
selected_areas = st.sidebar.multiselect("Area", areas, default=areas)

if len(dates) != 2:
    st.info("Choose a start and end date.")
    st.stop()

filtered = data[
    data.date.between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))
    & data.category.isin(selected_categories) & data.area.isin(selected_areas)
]
st.metric("Tickets in selection", f"{filtered.tickets.sum():,}")
if filtered.empty:
    st.info("No tickets match these filters.")
    st.stop()

st.subheader("Tickets by day")
st.line_chart(filtered.groupby("date")[["tickets"]].sum())
st.subheader("Ranked categories and areas")
ranked = (filtered.groupby(["category", "area"], as_index=False).tickets.sum()
          .sort_values(["tickets", "category", "area"], ascending=[False, True, True])
          .reset_index(drop=True))
ranked.insert(0, "rank", ranked.index + 1)
st.dataframe(ranked, hide_index=True, width="stretch")
