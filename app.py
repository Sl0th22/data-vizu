import streamlit as st

st.set_page_config(page_title="Data Storytelling Dashboard", layout="wide")

from sections import intro, overview, deep_dives, conclusions, data_preprocessing

st.sidebar.title("Navigation")
section = st.sidebar.radio("Aller à :", ["Introduction","Data preprocessing", "Deepdives","Overview", "Conclusion"])

if section == "Introduction":
    intro.show()
elif section == "Overview":
    overview.show()
elif section == "Deepdives":
    deep_dives.show()
elif section == "Data preprocessing":
    data_preprocessing.show()
else:
    conclusions.show()


st.markdown("---")
st.caption("Created by Henri SU- Data Visualization Project  Source : data.gouv.fr — Prix des contrôles techniques (Open Licence)" )
