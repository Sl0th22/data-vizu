import streamlit as st
import pandas as pd
from utils.io import load_data
from utils.prep import make_tables, preprocess
from utils.viz import line_chart, bar_chart, map_chart


def show():
    st.set_page_config(page_title="Data Storytelling Dashboard", layout="wide")


    df = load_data()

    with st.sidebar:
        st.header("Filters")
        df = preprocess(df)
        
        regions = st.multiselect("Region", sorted(df["nom_region"].unique()),  help="Select a region to filter the data for specific analyses. Removing everything to view national-level data.")
        carburants = st.multiselect("Type of carburant", sorted(df["cat_energie_libelle"].unique()),  help="Select a type of carburant to filter the data for specific analyses. Removing everything to view national-level data.")

        min_year = int(df["date_application_visite"].dt.year.min())
        max_year = int(df["date_application_visite"].dt.year.max())

        year_range = st.slider(
            "Years range",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
            format="%d"
        )

    st.sidebar.markdown("---")
    color_mode = st.sidebar.selectbox(
    "Select a color mode:",
    options=["Default", "Colorblind Safe"],
    index=0,
    help="Choose a palette adapted to accessibility needs."
)
    if regions:
        df = df[df["nom_region"].isin(regions)]

    if carburants:
        df = df[df["cat_energie_libelle"].isin(carburants)]

    start = pd.Timestamp(year_range[0], 1, 1)
    end = pd.Timestamp(year_range[1], 12, 31)
    df = df[(df["date_application_visite"] >= start) & (df["date_application_visite"] <= end)]


    tables = make_tables(df)

    # --- KPIs ---
    c1, c2, c3,c4 = st.columns(4)
    c1.metric("Average price (visite)", f"{df['prix_visite'].mean():.2f} €")
    c2.metric("Minimum price", f"{df['prix_visite'].min():.2f} €")
    c3.metric("Maximum price", f"{df['prix_visite'].max():.2f} €")
    c4.metric("Number of centers", f"{df['cct_denomination'].nunique()}")
    # --- Charts ---
    st.subheader("Evolution of the price over the time")
    line_chart(tables["timeseries"], color_mode)

    st.subheader("Comparaison by regions")
    bar_chart(tables["by_region"], color_mode)

    st.subheader("Map of the centers and their prices")
    map_chart(tables["geo"], color_mode)
