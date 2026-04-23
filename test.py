import pandas as pd
import plotly.express as px

df = pd.read_csv('vehicles_us.csv')

fig = px.histogram(df, x='odometer')

fig.show()