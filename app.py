import pandas as pd
import plotly.express as px
import streamlit as st

data = pd.read_csv("per_year.csv")
names = {"Days at 110°F or hotter": "hot_day", "Nights at 90°F or warmer": "warm_night"}

st.title("Is Phoenix getting hotter?")
choice = st.radio("Show", list(names))
first, last = int(data["year"].min()), int(data["year"].max())
start, end = st.slider("Years", first, last, (first, last))

shown = data[data["year"].between(start, end)]
st.plotly_chart(px.bar(shown, x="year", y=names[choice]))
st.caption("Summers (June to August). Data: Open-Meteo (open-meteo.com), modeled estimates.")