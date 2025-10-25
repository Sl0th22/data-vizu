import streamlit as st
import pandas as pd
data_info = [
    ["cct_siret", "int64 ", "SIRET number of the vehicle inspection center"],
    ["cct_denomination", "object ", "Business name or legal designation of the inspection center"],
    ["cct_adresse", "object ", "Full address of the center"],
    ["cct_code_postal", "int64  ", "Postal code"],
    ["cct_commune", "object ", "Municipality (city) name"],
    ["cct_departement", "object ", "Department code"],
    ["nom_departement", "object ", "Name of the department"],
    ["code_region", "int64  ", "Region code"],
    ["nom_region", "object ", "Name of the region"],
    ["cct_tel", "object ", "Contact phone number"],
    ["cct_url", "object ", "Website of the inspection center"],
    ["cct_update_date_time", "object ", "Last update date of the prices"],
    ["longitude", "float64", "Longitude"],
    ["latitude", "float64", "Latitude"],
    ["cat_vehicule_id", "int64  ", "Vehicle category ID"],
    ["cat_vehicule_libelle", "object ", "Type(s) of vehicle(s) inspected"],
    ["cat_energie_id", "int64  ", "Energy or fuel category ID"],
    ["cat_energie_libelle", "object ", "Type(s) of fuel(s) inspected"],
    ["prix_visite", "float64", "Inspection price (first visit)"],
    ["date_application_visite", "object ", "Effective date of inspection price"],
    ["prix_contre_visite_mini", "float64", "Minimum price for reinspection"],
    ["prix_contre_visite_maxi", "float64", "Maximum price for reinspection"],
    ["date_application_contre_visite", "object ", "Effective date of reinspection price"]
]

def show():
    st.set_page_config(page_title="Data Storytelling - Introduction", layout="wide")
    st.title("Introduction")
    st.markdown("""
    Welcome to the Data Storytelling Dashboard Project ! This application was created for a school project at EFREI PARIS for a module called Data Analysis & Visualization.  This dashboard provides insights into vehicle inspection prices across different
    regions and over time. You can explore trends, compare prices by region, and visualize the locations of inspection centers on a map.
    \nYou can explore the entire dataset with the "Overview" section, or dive into a specific story starting from that introduction to the conclusion""")
    st.markdown("---")
    st.title("Story - Context")
    st.markdown("The technical inspection is a mandatory precedure for vehicles in many countries in order to ensure that vehicles on the road meet safety and environmental standards. In France, this inspection is required" \
    " for all vehicle over 4 years old and must be renewed every 2 years. The cost of this inspection can vary signficantly from one region to another and over time.")
    st.markdown("---")
    st.title("Story - Problematic")
    st.markdown("How do technical inspection prices vary across different regions in France, and is there an optimal time to have this inspection carried out in order to minimize its cost?")
    st.markdown("---")
    st.title("Story - Data Source")
    st.markdown("The data used in this dashboard comes from the French government's open data platform, data.gouv.fr. The dataset contains information on vehicle inspection centers, including their locations, prices, and types of vehicles they service.\
                \n The dataset can be found [here](https://www.data.gouv.fr/datasets/prix-des-controles-techniques/).")
    st.markdown("The data was collected and published by the French Ministry of Ecological Transition and Solidarity. It is updated regularly to ensure accuracy and relevance. with a open Open License (Licence Ouverte / Open License version 2.0).")
    st.markdown("---")
    st.title("Story - Data Information")


    df_info = pd.DataFrame(data_info, columns=["Nom de colonne", "Type", "Description"])
    st.table(df_info)