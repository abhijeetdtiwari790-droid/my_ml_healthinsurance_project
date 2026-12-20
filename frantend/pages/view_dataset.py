import streamlit as st
import pandas as pd
import requests

API_URL = "https://my-ml-healthinsurance-project.onrender.com/api/get_predictions"


def view_dataset():
    st.title("Health Insurance Model Training")
    st.write("Your Csv Should Contain The Following Column Header")
    st.code("Customer_ID,Age,Gender,Marital_Status,Occupation,Annual_Income,BMI,Smoking_Status,Alcohol_Consumption,Exercise_Frequecy,Diabetes,Hypertension,Heart_Disease,Family_History,Number_of_Dependents,City_Type,Existing_Insurance,Claim_History,Preferred_Coverage,Permium_Budget,Coverage_Amount,Insurance_Company,Recommended_Plan,Selected_Plan")

    tab1, tab2 = st.tabs(["📊 Original Dataset (6000 rows)", "🧑‍💻 User Inputs - Table View"])

    with tab1:
        mydf = pd.read_csv("Healthinsurance.csv")
        
        col1,col2,col3 = st.columns(3)
        with col1:
            with st.container(border=True):
                st.metric(label="Total Missing Value:", value=int(mydf.isnull().sum().sum()))
        with col2:
            with st.container(border=True):
                st.metric(label="Total rows", value=int(mydf.shape[0]))
        with col3:
            with st.container(border=True):
                st.metric(label="Total Columns", value=int(mydf.shape[1]))
        st.dataframe(mydf, use_container_width=True)

    with tab2:
        st.info("User Table")
        st.caption("User Health Insurance Detail")
        if st.button("🔄 Refresh Table"):
            st.rerun()
        try:
            response = requests.get(API_URL, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if len(data) > 0:
                    pred_df = pd.DataFrame(data)
                    st.metric("Total User Inputs", len(pred_df))
                    st.dataframe(pred_df, use_container_width=True, hide_index=True)
                else:
                    st.info("No user inputs yet. Go to Prediction page and submit a form.")
            else:
                st.error(f"API Error {response.status_code}")
        except Exception as e:
            st.error(f"Flask backend not running at localhost:5000 - {e}")

view_dataset()
