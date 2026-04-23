import pandas as pd
import plotly.express as px
import streamlit as st

# título
st.header('Dashboard de análisis de autos usados en EE.UU.')

# cargar datos
df = pd.read_csv('vehicles_us.csv')

# checkbox histograma
build_hist = st.checkbox('Mostrar histograma del kilometraje')

if build_hist:
    st.write('Distribución del kilometraje de los vehículos')
    fig = px.histogram(df, x='odometer')
    st.plotly_chart(fig, use_container_width=True)

# checkbox scatter
build_scatter = st.checkbox('Mostrar relación precio vs kilometraje')

if build_scatter:
    st.write('Relación entre el precio y el kilometraje')
    fig = px.scatter(df, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)