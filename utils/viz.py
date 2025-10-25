import streamlit as st
import altair as alt
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import folium
import pydeck as pdk

def line_chart(df, color_mode="Default"):

    color_schemes = {
        "Default": {
            "single_color": "#1f77b4" 
        },
        "Colorblind Safe": {
            "single_color": "#D55E00"  
        }
    }

    settings = color_schemes.get(color_mode, color_schemes["Default"])

    chart = (
        alt.Chart(df)
        .mark_line(point=True)
        .encode(
            x=alt.X("date_application_visite:T", title="Date d'application"),
            y=alt.Y("prix_visite:Q", title="Prix moyen (€)"),
            tooltip=[col for col in df.columns if col in ["date_application_visite", "prix_visite", "nom_region"]],
        )
        .properties(height=350)
    )

    chart = chart.mark_line(point=True, color=settings["single_color"])

    st.altair_chart(chart, use_container_width=True)

@st.cache_data
def bar_chart(df, color_mode="Default"):
    color_schemes = {
        "Default": {"single_color": "#1f77b4"},
        "Colorblind Safe": {"single_color": "#D55E00"}
    }

    settings = color_schemes.get(color_mode, color_schemes["Default"])

    chart = (
        alt.Chart(df)
        .mark_bar(color=settings["single_color"])
        .encode(
            x=alt.X("prix_visite:Q", title="Prix moyen (€)"),
            y=alt.Y("nom_region:N", sort="-x", title="Région"),
            tooltip=["nom_region", "prix_visite"]
        )
        .properties(height=500)
    )

    st.altair_chart(chart, use_container_width=True)

@st.cache_data
def map_chart(df, color_mode="Default"):
    color_schemes = {
        "Default": {"rgb": [31, 119, 180, 160]}, 
        "Colorblind Safe": {"rgb": [213, 94, 0, 160]}  
    }

    settings = color_schemes.get(color_mode, color_schemes["Default"])
    color_rgb = settings["rgb"]

    st.pydeck_chart(pdk.Deck(
        initial_view_state=pdk.ViewState(
            latitude=df["latitude"].mean(),
            longitude=df["longitude"].mean(),
            zoom=5,
        ),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position='[longitude, latitude]',
                get_color=color_rgb,  
                get_radius=1000,
                pickable=True,
            ),
        ],
        tooltip={
            "text": "{nom_region}\nName:{cct_denomination}\nPrix: {prix_visite}€\nMinimum Price of the follow-up inspection : {prix_contre_visite_mini}€\nMaximum Price of the follow-up inspection: {prix_contre_visite_maxi}€"
        }
    ))


def plot_vehicle_distribution_by_region(df, color_mode = "Default"):
    color_schemes = {
    "Default": "category10",
    "Colorblind Safe": "tableau10",
    }
    
    palette = color_schemes.get(color_mode, "category10")

    chart = (
    alt.Chart(df)
    .mark_bar()
    .encode(
        x=alt.X("nom_region:N", title="Region", sort="-y"),
        y=alt.Y("percentage:Q", title="Part (%)"),
        color=alt.Color("cat_energie_libelle:N", title="Type of vehicle", scale=alt.Scale(scheme=palette)),
        tooltip=["nom_region", "cat_energie_libelle", alt.Tooltip("percentage", format=".1f"), "total"]
    )
    .properties(
        width=800,
        height=500,
        title="Repartition of the different types of vehicles by region"
        )
    )
    st.altair_chart(chart, use_container_width=True)




def plot_price_by_vehicle_type_in_region(df, region_name, color_mode = "Default"):

    color_palettes = {
        "Default": "coolwarm",
        "Colorblind Safe": "colorblind",
        "Professionnal Blue": "Blues"
    }
    palette = color_palettes.get(color_mode, "coolwarm")

    fig, ax = plt.subplots(figsize=(8, 5))
    has_count = "count" in df.columns
    sns.barplot(
        data=df,
        x="cat_energie_libelle",
        y="prix_visite",
        hue="cat_energie_libelle",
        palette=palette,
        ax=ax
    )
    ax.set_title(f"Average price by vehicle type in {region_name}", fontsize=12, pad=10)
    ax.set_xlabel("Type of vehicle")
    ax.set_ylabel("Average price (€) of the visit")
    ax.tick_params(axis='x', rotation=45)
    for i, bar in enumerate(ax.patches):
        height = bar.get_height()
        if has_count:
            count = df.iloc[i]["count"]
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 0.5,
                f"{int(count)}",
                ha="center",
                va="bottom",
                fontsize=9,
                color="black"
            )

    plt.tight_layout()
    st.pyplot(fig)


def plot_price_trend_over_time_in_region(df, region_name, color_mode = "Default"):
    if df.empty or df["prix_visite"].isnull().all():
        st.warning(f"No available data to plot for {region_name}.")
        return

    x = df["date_application_visite"].map(pd.Timestamp.toordinal).values
    y = df["prix_visite"].values
    a, b = np.polyfit(x, y, 1)
    df["trend_line"] = a * x + b

    color_options = {
        "Default": {"scatter": "blue", "line": "red"},
        "Colorblind Safe": {"scatter": "#0072B2", "line": "#D55E00"}, 
    }

    colors = color_options.get(color_mode, color_options["Default"])

    plt.figure(figsize=(10, 6))

    sns.scatterplot(
        x="date_application_visite", 
        y="prix_visite", 
        data=df, 
        color=colors["scatter"], 
        alpha=0.6, 
        label="real prices"
    )

    plt.plot(
        df["date_application_visite"], 
        df["trend_line"], 
        color=colors["line"], 
        linewidth=3, 
        label="linear tendancy"
    )

    plt.title(f"Linear tendency of the average price of the inspection in {region_name} over time")
    plt.xlabel("Date of the visit")
    plt.ylabel("price of the visit (€)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()

    st.pyplot(plt.gcf())

def plot_bar_price_per_day(df, region_name, color_mode = "Default"):
    plot_df = df.reset_index()
    plot_df.columns = ['day_of_week', 'average_price']

    palette_map = {
        "Default": ("red", "steelblue"),
        "Colorblind Safe": ("#D55E00", "#0072B2"),  
    }

    highlight_color, other_color = palette_map.get(color_mode, palette_map["Default"])

    best_day = df.idxmin()

    color_condition = alt.condition(
        alt.datum.day_of_week == best_day,
        alt.value(highlight_color),
        alt.value(other_color)
    )

    chart = alt.Chart(plot_df).mark_bar().encode(
        x=alt.X('day_of_week', sort=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']),
        y='average_price',
        color=color_condition,
        tooltip=[alt.Tooltip('day_of_week'), alt.Tooltip('average_price', format='.2f')]
    ).properties(
        width=700,
        height=400,
        title=f"Average price of the technical inspection in {region_name}"
    )

    st.altair_chart(chart, use_container_width=True)

def plot_price_map_regions(df, color_mode = "Default"):
    color_palettes = {
        "Default": {"highlight": "red", "normal": "blue"},
        "Colorblind Safe": {"highlight": "#D55E00", "normal": "#0072B2"},  
    }
    colors = color_palettes.get(color_mode, color_palettes["Default"])
    
    m = folium.Map(location=[47, 2], zoom_start=6)

    min_radius = 5
    max_radius = 25
    min_price = df["prix_visite"].min()
    max_price = df["prix_visite"].max()

    for _, row in df.iterrows():
        if max_price == min_price:
            radius = (min_radius + max_radius) / 2 
        else:
            radius = min_radius + (row["prix_visite"] - min_price) / (max_price - min_price) * (max_radius - min_radius)

        color = colors["highlight"] if row["nom_region"] == "Île-de-France" else colors["normal"]
        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=radius,
            color=color,
            fill=True,
            fill_opacity=0.6,
            popup=f"{row['nom_region']}: {row['prix_visite']:.2f} €"
        ).add_to(m)

    return m

def plot_price_distribution_per_months(df, region_name, color_mode = "Default"):
    month_names = {
        1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
    }
    df["month_name"] = df["month"].map(month_names)

    all_months = pd.DataFrame({
        "month": range(1, 13),
        "month_name": [month_names[m] for m in range(1, 13)]
    })
    df = pd.merge(all_months, df, on=["month", "month_name"], how="left")

    best_month = df.loc[df["average_price"].idxmin(), "month_name"] if df["average_price"].notna().any() else None

    palette_options = {
        "Default": ("green", "steelblue"),
        "Colorblind Safe": ("#009E73", "#56B4E9"), 
    }
    highlight_color, normal_color = palette_options.get(color_mode, palette_options["Default"])

    color_condition = alt.condition(
        alt.datum.month_name == best_month,
        alt.value(highlight_color),
        alt.value(normal_color)
    )
    bars = alt.Chart(df).mark_bar().encode(
        x=alt.X('month_name:N', sort=list(month_names.values()), title='Month'),
        y=alt.Y('average_price:Q', title='Average price (€)'),
        color=color_condition,
        tooltip=[
            alt.Tooltip('month_name', title='Month'),
            alt.Tooltip('average_price', format='.2f', title='Avg price (€)'),
            alt.Tooltip('count_vehicles', title='Number of inspections')
        ]
    )

    line = alt.Chart(df).mark_line(color='red', strokeWidth=3).encode(
        x=alt.X('month_name:N', sort=list(month_names.values())),
        y='average_price:Q'
    )

    chart = (bars + line).properties(
        width=700,
        height=400,
        title=f'Average price of the technical inspection per month in {region_name}'
    )

    st.altair_chart(chart, use_container_width=True)

def plot_price_comparison(price_df, region_name, color_mode = "Default"):


    melted = price_df.melt(
        id_vars=["month_name"],
        value_vars=["avg_visite", "avg_contre_mini", "avg_contre_maxi"],
        var_name="Type",
        value_name="Average_Price"
    )

    mapping = {
        "avg_visite": "Technical inspection (visit)",
        "avg_contre_mini": "Re-inspection (min)",
        "avg_contre_maxi": "Re-inspection (max)"
    }
    melted["Type"] = melted["Type"].map(mapping)

    palette_options = {
        "Default": "category10",
        "Colorblind Safe": "tableau10",
    }
    palette = palette_options.get(color_mode, "category10")

    chart = (
        alt.Chart(melted)
        .mark_line(point=True)
        .encode(
            x=alt.X("month_name:N", sort=list(mapping.values()), title="Month"),
            y=alt.Y("Average_Price:Q", title="Average price (€)"),
            color=alt.Color("Type:N", title="Type of price", scale=alt.Scale(scheme=palette)),
            tooltip=[
                alt.Tooltip("month_name", title="Month"),
                alt.Tooltip("Type", title="Price type"),
                alt.Tooltip("Average_Price", format=".2f", title="Avg price (€)")
            ]
        )
        .properties(
            title=f"Average inspection and reinspection prices per month in {region_name}",
            width=700,
            height=400
        )
    )

    st.altair_chart(chart, use_container_width=True)

