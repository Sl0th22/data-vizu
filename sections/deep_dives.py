import streamlit as st
import utils.viz as viz
from utils.io import load_data
from utils.prep import preprocess, make_tables_deepdives, get_price_by_type, get_moment_price_by_region, daily_price_by_region,make_table_price_per_month, make_table_comparison_prices
from streamlit_folium import st_folium

def show():
    st.set_page_config(page_title="Data Storytelling - Deep Dives", layout="wide")
    st.title("Story ")
    df = load_data()
    df = preprocess(df)
    st.dataframe(df.head(10))

    # --- Filter by region ---
    regions = ["France"] + sorted(df["nom_region"].unique().tolist())
    selected_region = st.sidebar.selectbox("Select a region to analyze:", regions, help="Select a region to filter the data for specific analyses. Choose 'France' to view national-level data.")

    # -- Filter color
    st.sidebar.markdown("---")
    color_mode = st.sidebar.selectbox(
    "Select a color mode:",
    options=["Default", "Colorblind Safe"],
    index=0,
    help="Choose a palette adapted to accessibility needs."
)
    # --- What is the repartition of the different types of vehicles in France ? ---
    st.markdown("---")
    st.subheader("What is the repartition of the different types of vehicles in France ?")
    st.markdown("It is important to know the tendency of each region to have a specific type of vehicle. It can maybe impact the price of the technical inspection.")
    tables = make_tables_deepdives(df)
    viz.plot_vehicle_distribution_by_region(tables['per_region'], color_mode)
    st.subheader("Analysis")
    st.markdown("""According to this graph, we can see that the proportion of the different types of vehicles is quite the same in the different 
                regions of France. We can already think that if there's a variation of the price, it wouldn't be a big one.
                However, we can see that the islands (Martinique, Corse, Guadeloupe, Réunion) have a small proportion of gaz vehicles compared to the other regions which maybe can cause a bigger variation of the inspection cost. We can also
                see that the data for the islands is not big enough to compare it properly.""")

    # --- Does the vehicle type really impact the price ? ---
    st.markdown("---")
    st.subheader("Does the vehicle type really impact the price ?")
    st.info("In this barplot, the default parameter is set to France. You can select a specific region for this plot in the sidebar.")
    prix_by_type = get_price_by_type(df, selected_region)
    viz.plot_price_by_vehicle_type_in_region(prix_by_type, selected_region, color_mode)
    st.subheader("Analysis")
    st.markdown("""According to this graph, we can see that the type of vehicle really impacts the price of the technical inspection.
                We can see that the gaz vehicles are the highest priced vehicled while the diesel and essence vehicles are the cheapest ones.
                This can be explained by the fact that gaz vehicles are more complex to check because they have two different engines and can take more time to check""")
    
    # --- Is the Ile-de-France region the cheapest one ? ---
    st.markdown("---")
    st.subheader("Is the Ile-de-France region the cheapest one ?")
    st.markdown("In order understand the impact of the vehicle type on the price, we will see if ile-de-France would be one of cheapest region because they use less gaz type vehicle")
    m = viz.plot_price_map_regions(tables["region_summary"], color_mode)
    st_folium(m, width=800, height=500)
    st.subheader("Analysis")
    st.markdown("""In this map, we can observe that the islands tends to have a more expensive investigations price while the center and the south-west of France tends to be the cheapest.
                According to the type vehicle repartition graph and the low data we have on the islands, we can still think that the high cost of the inspection is due to external factors like the logistics, the transport of the material, etc. but it 
                only a hypothesis. We can see that the Ile-de-France region is not the most expensive region but it is not the cheapest one. The most expensive one would be Corse while the cheapest would be Centre-Val de Loire.  \n"""
                
                """In conclusion, according to the previous observations, we can't really take assumption with the islands because of the low data we have but for the mainland, we can see that the price repartition follows the "Diagonal du vide", a surname given
                to a diagonal going from the North-East to the South-West of France where the population density is quite low. We can suppose that the less populated a region is, the less the price of the technical inspection is.""")

    # --- Is there a perfect day ? ---
    st.markdown("---")
    st.subheader("Is there a perfect day?")
    st.info("In this barplot, the default parameter is set to France. You can select a specific region for this plot in the sidebar.")
    st.markdown("Unfortunately, most of the time, the price can vary depending on the day of the week and even the hour for some domains like flights. It is interesting to know if there is a difference" \
    " depending on the day of the week.")
    tables = daily_price_by_region(df, selected_region)
    viz.plot_bar_price_per_day(tables, selected_region, color_mode)
    st.subheader("Analysis")
    st.markdown("""In the national scale, the average price seems to be quite fair every day of the week with a little variation of 1 euro at most
                and the cheapest day would be Friday while the most expensive one would be monday. However, if we take a deeper look at some particular regions,
                like Bourgogne-Franche-Comté, the difference can be more important with a variation of almost 6 euros between the cheapest day (Saturday) and the most expensive one (Sunday).""")

    # --- Is it the best moment to do the technical inspection in France ? ---
    st.markdown("---")
    st.subheader("Is it the best moment to do the technical inspection in France ?")
    st.info("In this graph, the default parameter is set to France. You can select a specific region for this plot in the sidebar.")
    st.markdown("""It is important to know the price of the technical inspection per region but it is also something necessary to know if there is a perfect moment to do it in order to minimize the cost of it.""")
    timeseries = get_moment_price_by_region(df, selected_region)
    viz.plot_price_trend_over_time_in_region(timeseries, selected_region, color_mode)
    st.subheader("Analysis")
    st.markdown("""In this graph, we can see that the trend is slowly increasing over time in the national scale but if we take a deeper look at some particular regions,
                we can see that sometimes the trend is not the same as the national one. Corse, Hauts-de-France and Provence-Alpes-Côte d'Azur have a decreasing trend over time 
                supposing that the more you wait, the least expensive it will be. However, most of the regions have an increasing trend over time supposing that the more you wait, the more expensive it will be.
                We can also see that there is a seasonality in the price of the technical inspection, most of the the data points are grouped at the begining and the end of a year starting from the end of 2020.""")
    
    # --- Is the price of the technical inspection in France depends on the months ? ---
    st.markdown("---")
    st.subheader("Is the price of the technical inspection in France depends on the months ?")
    st.info("In this barplot, the default parameter is set to France. You can select a specific region for this plot in the sidebar.")
    price = make_table_price_per_month(df, selected_region)
    viz.plot_price_distribution_per_months(price, selected_region, color_mode)
    st.subheader("Analysis")
    st.markdown("""
    The number of inspections also shows a strong seasonal pattern.
    It starts very high in January (around 19,310 checks) and gradually decreases until July,
    where the activity reaches its lowest point (about 1,948 inspections).
    Then, the number increases sharply again in October (around 11,574),
    before falling to about 4,000 in November and December.

    This pattern strongly suggests a behavioral link with school holidays and travel periods.
    During spring and summer months, many drivers postpone their inspections until after their vacations or before renewed travel seasons.
    The October rebound likely reflects post-summer catch-up demand and vehicle preparations before winter.
    The low demands during the summer can be explained by the french people going to holidays.
    """)

    # --- How do inspection and reinspection prices evolve over months ? ---
    st.markdown("---")
    st.subheader("How do inspection and reinspection prices evolve over months ?")
    st.info("This plot compares average prices for technical inspections and re-inspections (min and max).")

    price_comparison = make_table_comparison_prices(df, selected_region)
    viz.plot_price_comparison(price_comparison, selected_region, color_mode)

    st.subheader("Analysis")
    st.markdown("""This chart shows that inspection and re-inspection prices follow a similar seasonal pattern.
    The technical inspection price remains consistently high around €85/90 all year, showing only slight month-to-month variations.
    The “Re-inspection (max)” price is steady around €35, while the “Re-inspection (min)” line is lower and more variable, particularly showing a slight increase in August and September.
    The relative stability of these values compared to seasonal volume fluctuations suggests that prices are mainly regulated while the increases for re-inspections at specific periods 
    (like late summer) may reflect organizational factors in some regions or centers.""")





