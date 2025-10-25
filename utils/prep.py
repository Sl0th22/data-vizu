import pandas as pd
import streamlit as st

@st.cache_data
def preprocess(df):# The choice of thoses actions were detailed in the file data_preprocessing.py
    # Drop the unnecessary columns
    df = df.drop(
    columns=[
        'cct_adresse', 'cct_tel', 'cct_url',
        'cat_vehicule_id', 'cat_energie_id',
        'date_application_contre_visite'
    ]
)
    # We have a loss of <1% of te data, so we can drop the rows with missing values
    df = df.dropna()
    # no duplicates
    # the date were in object format so we convert them to datetime
    df["date_application_visite"] = pd.to_datetime(df["date_application_visite"], errors="coerce")
    df["cct_update_date_time"] = pd.to_datetime(df["cct_update_date_time"], errors="coerce")

    # they were some outliers in the prices because we had minimum going to 999 and maximum going to 0 so we remove them. 
    df = df[df["prix_visite"] > 25]
    df = df[df["prix_visite"] < 200]
    df = df[df["prix_contre_visite_mini"] > 0]
    df = df[df["prix_contre_visite_maxi"] > 10]
    df = df[df["prix_contre_visite_maxi"] < 200]

    return df

@st.cache_data
# make_table of the skeleton, overview
def make_tables(df):    
    timeseries = (
        df.groupby("date_application_visite")["prix_visite"]
        .mean()
        .reset_index()
    )

    by_region = (
        df.groupby("nom_region")["prix_visite"]
        .mean()
        .reset_index()
        .sort_values("prix_visite", ascending=False)
    )

    geo = df[["cct_denomination","prix_visite", "prix_contre_visite_mini", "prix_contre_visite_maxi","latitude","longitude","nom_region"]].copy()

    return {"timeseries": timeseries, "by_region": by_region, "geo": geo}

@st.cache_data
def make_tables_deepdives(df):
    ## Vehicle type distribution by region
    table = (
        df.groupby(["nom_region", "cat_energie_libelle"])
        .size()
        .reset_index(name="count")
    )
    total_by_region = table.groupby("nom_region")["count"].sum().reset_index(name="total")
    table = table.merge(total_by_region, on="nom_region")
    table["percentage"] = (table["count"] / table["total"]) * 100

    region_summary = df.groupby("nom_region").agg({
        "prix_visite": "mean",
        "latitude": "mean",
        "longitude": "mean"
    }).reset_index()

    return {"per_region": table, "region_summary": region_summary}

@st.cache_data
def get_price_by_type(df, region_name):
    if region_name != "France":
        df_filtered = df[df["nom_region"] == region_name].copy()
    else:
        df_filtered = df.copy()
    
    prix_by_type = (
        df_filtered.groupby("cat_energie_libelle")["prix_visite"]
        .mean()
        .reset_index()
        .sort_values("prix_visite", ascending=False)
    )
    count_by_type = (
        df_filtered.groupby("cat_energie_libelle").size().reset_index(name="count")
    )
    return prix_by_type.merge(count_by_type, on="cat_energie_libelle")

@st.cache_data
def get_moment_price_by_region(df,region_name):
    if region_name != "France":
        df_filtered = df[df["nom_region"] == region_name].copy()
    else:
        df_filtered = df.copy()
    timeseries = df_filtered.groupby("date_application_visite")["prix_visite"].mean().reset_index()
    return timeseries

@st.cache_data
def daily_price_by_region(df, region_name):
    if region_name != "France":
        df_filtered = df[df["nom_region"] == region_name].copy()
    else:
        df_filtered = df.copy()
    
    df_filtered['day_of_week'] = df_filtered['date_application_visite'].dt.day_name()
    price_per_day = df_filtered.groupby('day_of_week')['prix_visite'].mean().reindex(
        ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    )
    return price_per_day

@st.cache_data
def make_table_price_per_month(df, region_name):
    if region_name != "France":
        df_filtered = df[df["nom_region"] == region_name].copy()
    else:
        df_filtered = df.copy()
        
    df_filtered["month"] = df_filtered["date_application_visite"].dt.month

    price_per_month = (
        df_filtered.groupby("month")
        .agg(
            average_price=("prix_visite", "mean"),
            count_vehicles=("prix_visite", "count")
        )
        .reset_index()
    )

    return price_per_month


@st.cache_data
def make_table_comparison_prices(df, region_name):
    if region_name != "France":
        df_filtered = df[df["nom_region"] == region_name].copy()
    else:
        df_filtered = df.copy()

    df_filtered["month"] = df_filtered["date_application_visite"].dt.month

    price_comparison = (
        df_filtered.groupby("month").agg(
            avg_visite=("prix_visite", "mean"),
            avg_contre_mini=("prix_contre_visite_mini", "mean"),
            avg_contre_maxi=("prix_contre_visite_maxi", "mean")
        ).reset_index()
    )

    month_names = {
        1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
    }
    price_comparison["month_name"] = price_comparison["month"].map(month_names)

    return price_comparison

