import streamlit as st

def show():
    st.set_page_config(page_title="Conclusion", layout="wide")
    st.subheader("Summary of the insights")
    st.markdown("""
    - The distribution of vehicles types is pretty fair accross France, with the exception of the islands, which have fewer gas-powered vehicles.  
    - The type of vehicle has a significant impact on the price of the inspection, with a gas-powered vehicles being the most expensive.
    - The île-de-France which has a lesser proportion of gas-powered vehicle is neither the most expensive nor the cheapest, while Corsica is the most expensive and the Centre-val de Loir region is the cheapest.
    - The cheapest areas seems to be a line from the north-east to the south-west while the coasts and the capital seems to be more expensive.
    - Price variations depending on the day of the week are low at the national scale but can reach 6 euros in some regions.
    - There is a seasonal and annual price trend, with a slight "monthly" effect and a certain increase over the years.
    - Inspections and counter-inspections follow similar patterns, with prices remaining fairly stable despite seasonal fluctuations in volume.
    """)
    st.markdown("---")
    st.subheader("Explaination")
    st.markdown("""
    - We can see that the price repartition follows the "Diagonal du vide", a surname given to a diagonal going from the North-East to the South-West of France where the population density is quite low. We can suppose that the less populated a region is, the less the price of the technical inspection is.
    - The gradual increases of the national inspection price can be possibly explained by the market adaptation (e.g the Ukraine war) or technical requirements
    - The increase in demand and high prices is due to seasonal behavior, which can be explained by the return to work after the holidays, preparations for winter and vacations, and a review after the summer holidays.
    """)
    st.markdown("---")
    st.subheader("Limits & Nuance")
    st.markdown("""
    - The database is not "complete" due to the lack of data for the DROMs (islands), so it is pretty difficult to compare with it.
    - There's also a lack of some variables like accessibility, density of the center, average income, time taken for each inspection.
    - It is difficult to explain why the price is high or low because we don't have any social variables like the poverty rate per region, population density or average income per region.
    - The study is based on certain specific centers so it the study would be more accurate if the dataset could include all the center but the size of the document would be impossible to analyse for a computer lambda.
    - The results can explain the variables but according to the subject, the price can be affected by many other elements like logistics, salary cost, local rules, number of concurrents etc. which is not captured by the dataset.
    - Sometimes, some biais can happen like promotional prices, discounts can false the real "value" of the price.
    """)
    st.subheader("Conclusion")
    st.markdown("""
    In conclusion, the analysis highlights clearly regional disparities in technical investigation price across France country. The most affordable areas generally follow the "Diagonal du Vide" from the northest to the southwest, where the population density is lower.
    While coastal regions and urban areas display higher average prices.
    Regarding to the timing, while national price variations over the week remain small, some regions show up to 6 euros difference depending on the day. Seasonal patterns can also be seen : price tend to rise during periods of high demands while the number of investigations follows the vacantion periods.
    Overall, the regional and temporal trends offer valuable insights but the addition of many external factors can explain more clearly the study. A more complete dataset including socioeconomic variables would help to enhance our comprehension of the 
    mechanism behind the price disparities.
    """)
