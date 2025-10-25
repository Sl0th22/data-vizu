import pandas as pd
import streamlit as st
import os 

@st.cache_data
def load_data():
    base_path = os.path.dirname(__file__)  
    data_path = os.path.join(base_path, "..", "data", "prix-controle-technique.csv")

    df = pd.read_csv(data_path, sep=';', low_memory=False)
    return df


