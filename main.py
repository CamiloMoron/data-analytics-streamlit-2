import streamlit as st
from api_kpis import plot_kpis
from api_altair import plot_altair_benchmark, plot_altair_insights
from data_loader import filter_df_by_year, get_data_api, load_csv_data


st.set_page_config(layout="wide", page_title="Dashboard Pro", page_icon="📊")

# --- SIDEBAR: CONFIGURACIÓN ---
st.sidebar.title("🛠️ Configuración")

api_url_input = st.sidebar.text_input(
    "URL",
    value="https://restcountries.com/v3.1/all?fields=name,region,population,area,capital,cca3",
)

df_api = get_data_api(api_url_input)

region = st.sidebar.selectbox("Región", sorted(df_api["region"].unique()))
df_api_filtered = df_api[df_api["region"] == region]

st.sidebar.divider()
uploaded_file = st.sidebar.file_uploader("Gapminder CSV", type=["csv"])

# 1. Cargamos la data (con cache)
df_raw_csv = load_csv_data(uploaded_file)

# Filtramos (la función ahora tiene la 'key' interna para el slider)
df_csv_filtered, year = filter_df_by_year(df_raw_csv)

st.dataframe(df_api_filtered)


tab_api, tab_csv = st.tabs(["🌍 API Data Analysis", "📈 Gapminder CSV Analysis"])

# --- TAB 1: API DATA ---
with tab_api:
    top_left, top_right = st.columns((2, 1))
    with top_left:
        st.subheader("📊 Key Metrics")
        plot_kpis(df_api_filtered)

    st.divider()

    mid_left, mid_right = st.columns(2)
    with mid_left:
        st.subheader("📊 Análisis de Correlación: Población vs PIB")
        plot_altair_insights(df_filtered=df_api_filtered, region_name=region)
    with mid_right:
        st.subheader("📋 Análisis de Barras: Población vs País")
        plot_altair_benchmark(df_filtered=df_api_filtered, region_name=region)



