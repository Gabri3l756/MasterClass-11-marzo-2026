import streamlit as st
import numpy as np
import pandas as pd


# Configuracion inicial
st.set_page_config(
    page_title="Mi Aplicación Streamlit",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título de la aplicación
st.title("Bienvenido a Mi Aplicación Streamlit")

np.random.seed(42)
fechas = pd.date_range(start='2023-01-01', end='2023-12-31')
df = pd.DataFrame({
    'Fecha': fechas,
    'Ventas': np.random.randint(100, 500, size=len(fechas)),
    'Categoria': np.random.choice(['Tecnologia', 'Ropa', 'Hogar'], size=len(fechas))
})

# panel filtros
st.sidebar.header("Filtros")
categoria = st.sidebar.selectbox("Filtrar por categoria",list(df['Categoria'].unique()))



df_filtrado = df.copy()

# NAVEGACION

tab_dashboard, tab_analisis = st.tabs(["📈 Dashboard", "😁 Análisis"])

with tab_dashboard:
    st.subheader("Dashboard")
    if categoria:
        df_filtrado = df_filtrado[df_filtrado['Categoria'] == categoria]

    st.dataframe(df_filtrado)


