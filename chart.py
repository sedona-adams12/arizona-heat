import pandas as pd
import plotly.express as px

per_year = pd.read_csv("per_year.csv")

fig = px.line(
    per_year,
    x="year",
    y=["hot_day", "warm_night"],
    title="Phoenix summers: hot days and warm nights",
    labels={"value": "Days per summer", "year": "Year", "variable": "Measure"},
)
fig.show()