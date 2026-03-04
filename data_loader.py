import pandas as pd
import requests
import streamlit as st


# ---------------------------------------------------
# FETCH AND CACHE API DATA
# ---------------------------------------------------
@st.cache_data
def get_data_api(url):
    response = requests.get(url)
    data = response.json()

    df = pd.json_normalize(data)
    df = df[["name.common", "region", "population", "area", "capital", "cca3"]].rename(
        columns={"name.common": "country"}
    )
    return df

@st.cache_data
def load_csv_data(uploaded_file):
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        return df
    return None


def filter_df_by_year(df, year_col="year"):
    if df is not None and year_col in df.columns:
        y_min, y_max = int(df[year_col].min()), int(df[year_col].max())

        # Agregamos el parámetro key="slider_gapminder"
        selected_year = st.sidebar.slider(
            "Selecciona el Año",
            y_min,
            y_max,
            y_max,
            key="slider_gapminder",  # <-- Esto evita el error de duplicado
        )

        return df[df[year_col] == selected_year], selected_year
    return None, None