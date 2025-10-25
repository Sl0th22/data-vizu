import streamlit as st
import pandas as pd
from utils.io import load_data
import seaborn as sns
import matplotlib.pyplot as plt

def show():
    st.set_page_config(page_title="Data Preprocessing", layout="wide")
    st.title("DATA PREPROCESSING")
    st.markdown("""**Firstly we are going to load the data from a csv file using pandas library.**""")
    df = load_data()
    st.write("**Here is a preview of the dataset:**")
    st.dataframe(df.head())
    st.markdown("""**We can see that the dataset contains several columns with different types of data.** 
                \n**Now we are going to check more about thoses data :** """)
    st.dataframe(df.describe(include ='all'))
    st.markdown("""**In this describe, it is normal to see NaN :**   
- **statistics like mean, std, min, max can apply only for numerical columns**  
- **statistics like unique, top, freq can only apply for objects columns**""")
    st.write("**We can also check the shape of our dataset**")
    st.dataframe(df.shape)
    st.write("**Now we will take a look at the types of our dataset in order to find possible problems :**")
    st.dataframe(df.dtypes)
    ## problems in the dataset
    st.markdown("""**By catching the infos of our dataset, we can already see some problems :**   
 - **date_aplication_visite, date_application_contre_visite and cct_update_date_time are in object types while it should be datetime**
 - **there're a lot of categories that will be useless for our study.\n We are going to fix these problems at first and then we'll take a deeper look at our dataset**""")
    ## drop unnecessary columns
    df = df.drop(
    columns=[
        'cct_adresse', 'cct_tel', 'cct_url',
        'cat_vehicule_id', 'cat_energie_id',
        'date_application_contre_visite'
    ]
)
    
    st.markdown("**We drop the unnecessary columns that won't bring any insights to our study.**")
    st.dataframe(df.dtypes)
    st.dataframe(df.shape)
    
    ## missing values
    st.markdown("**we are going to check if there're some missing values :**")
    st.dataframe(df.isnull().sum())
    st.markdown("""**We can see that there're still some missing values in several columns but our dataset is big enough to consider dropping the rows.\nWe have 131136 lines so we can consider that we can drop all the lines that has Na in its data. 199/131136 = 0,001517 which is about 0.15% of our dataset.**""")
    df = df.dropna()
    st.markdown("**We drop the rows with missing values.**")
    st.dataframe(df.isnull().sum())
    st.dataframe(df.shape)
    
    ## duplicates
    st.markdown("**We can also check if there're some duplicates in our dataset :**")
    st.dataframe(df[df.duplicated()])
    st.markdown("**We can see that there aren't any duplicates in our dataset.**")
    
    ## convertion
    st.markdown("**Now we are going to convert the date columns to datetime format :**")
    df["date_application_visite"] = pd.to_datetime(df["date_application_visite"], errors="coerce")
    df["cct_update_date_time"] = pd.to_datetime(df["cct_update_date_time"], errors="coerce")
    st.dataframe(df.dtypes)
    st.markdown("**We can see that the date_application_visite and cct update date time are now in datetime format.**")
    
    ## standardization/normalization
    st.markdown("**Now we to see if we have to normalize/standardize our dataset by looking at the min, max of the prices**")
    st.dataframe(df[["prix_visite", "prix_contre_visite_mini", "prix_contre_visite_maxi"]].describe())
    
    ## outliers
    st.markdown("""**The means are in the same unity but we can see that there're some outliers in the prices because we have minimum going to 999 and maximum going to 0.\nWe are going to remove them.**""")
    
    fig, ax = plt.subplots(figsize=(12, 6))  
    sns.scatterplot(x=df.index, y=df["prix_visite"], ax=ax) 
    ax.set_title("Prices before Outlier Removal", fontsize=14)
    ax.set_xlabel("Index", fontsize=12)
    ax.set_ylabel("Price of the visit (€)", fontsize=12) 
    st.pyplot(fig)

    st.markdown("""**By plotting the prix_visite columns, we can see more easily the outliers from our dataset and we can see that there are only 11 values that are above 200 and a lot of values are at 0 which is pretty weird for a technical visit**""")
    st.write("The number of 0 are:", df[df["prix_visite"] == 0].shape[0])
    
    ## removing outliers from prix_visite
    df = df[df["prix_visite"] > 25]
    df = df[df["prix_visite"] < 200]
    
    st.markdown("**We remove the outliers by keeping only the prices between 25 and 200.**")
    fig, ax = plt.subplots(figsize=(12, 6))  
    sns.scatterplot(x=df.index, y=df["prix_visite"], ax=ax)  
    ax.set_title("Prices after Outlier Removal", fontsize=14)
    ax.set_xlabel("Index", fontsize=12)
    ax.set_ylabel("Price of the visit (€)", fontsize=12)
    st.pyplot(fig)

    ## prix contre mini
    st.markdown("**We remove the outliers from the prix_contre_visite_mini.**")
    fig, ax = plt.subplots(figsize=(12, 6))  
    sns.scatterplot(x=df.index, y=df["prix_contre_visite_mini"], ax=ax) 
    ax.set_title("Minimum prices of the counter-inspection before Outlier Removal", fontsize=14)
    ax.set_xlabel("Index", fontsize=12)
    ax.set_ylabel("Price of the minimum contre-visite (€)", fontsize=12)
    st.pyplot(fig) 

    ## removing outliers from prix_contre_visite_mini
    df = df[df["prix_contre_visite_mini"] > 0]

    st.markdown("**We remove the outliers by keeping only the prices above 0.**")
    fig, ax = plt.subplots(figsize=(12, 6))  
    sns.scatterplot(x=df.index, y=df["prix_contre_visite_mini"], ax=ax) 
    ax.set_title("Minimum prices of the counter-inspection after Outlier Removal", fontsize=14)
    ax.set_xlabel("Index", fontsize=12)
    ax.set_ylabel("Price of the minimum contre-visite (€)", fontsize=12)
    st.pyplot(fig) 

    ## prix contre maxi
    st.markdown("**We can see that there are still some outliers in the prix_contre_visite_maxi column so we are going to remove them by keeping only the prices below 200.**")
    fig, ax = plt.subplots(figsize=(12, 6))  
    sns.scatterplot(x=df.index, y=df["prix_contre_visite_maxi"], ax=ax) 
    ax.set_title("Maximum prices of the counter-inspection before Outlier Removal", fontsize=14)
    ax.set_xlabel("Index", fontsize=12)
    ax.set_ylabel("Price of the minimum contre-visite (€)", fontsize=12)
    st.pyplot(fig) 

    ## removing outliers from prix_contre_visite_maxi
    df = df[df["prix_contre_visite_maxi"] > 10]
    df = df[df["prix_contre_visite_maxi"] < 200]

    fig, ax = plt.subplots(figsize=(12, 6))  
    sns.scatterplot(x=df.index, y=df["prix_contre_visite_maxi"], ax=ax)
    ax.set_title("Maximum prices of the counter-inspection after Outlier Removal", fontsize=14)
    ax.set_xlabel("Index", fontsize=12)
    ax.set_ylabel("Price of the minimum contre-visite (€)", fontsize=12)
    st.pyplot(fig) 
    st.markdown("**We remove the outliers by keeping only the prices between 10 and 200.**")
    st.dataframe(df[["prix_visite", "prix_contre_visite_mini", "prix_contre_visite_maxi"]].describe())

    st.markdown("---")
    st.markdown("### **Now our dataset is clean and ready to be used for our analysis.**")
    st.dataframe(df.head(20))
    st.dataframe(df.shape)
    st.write("By removing all the NaN and the outliers, we went from 131136 to", df.shape[0], "lines. which is a loss of 11.7% of the data, so it is acceptable.")
