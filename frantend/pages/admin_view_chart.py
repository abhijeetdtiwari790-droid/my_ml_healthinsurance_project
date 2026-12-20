import streamlit as st
import pandas as pd
import numpy as np
#import matplotlib.pyplot as plt
#import seaborn as sns
import plotly.express as px
def view_chart():
    st.subheader("📊 HealthInsurance Dataset Visualization Dashboard")
    df = pd.read_csv("Healthinsurance.csv")
    st.sidebar.header("📈 Chart Settings")
    df.rename(columns={"Exercise_Frequecy":"Exercise_Frequency", "Permium_Budget":"Premium_Budget"}, inplace=True)
    #Data Cleaning
    yes_no_cols = ['Diabetes','Hypertension','Family_History','Existing_Insurance']
    df['Heart'] = df['Heart_Disease'].map({0:'No', 1:'Yes'})
    for col in yes_no_cols:
        df[col] = df[col].map({'No':0,'Yes':1})
    df['Has_Claim'] = (df['Claim_History'] > 0).astype(int)
    #filtering by Insurance Company
    Insurance_Company_filter = st.sidebar.selectbox("Filtering By Insurance Company Wish",options=list(df['Insurance_Company'].unique()))
    df = df[df['Insurance_Company']==Insurance_Company_filter]
    #Filtering City Wish
    city_filter = st.sidebar.multiselect("Filter by City Type:", options=df['City_Type'].unique(), default=df['City_Type'].unique())
    if city_filter:
        df = df[df['City_Type'].isin(city_filter)]
    else:
        st.warning("Please! Select Your City")
    #Filtering Age wish With Slider setting
    with st.sidebar.expander("⚙️ Advanced Filters - Sliders", expanded=False):
        min_age_data = int(df['Age'].min())
        max_age_data = int(df['Age'].max())
        Selected_Age = st.slider(
            "Select Age Range",
            min_value = min_age_data,
            max_value = max_age_data,
            value=(min_age_data,max_age_data),
            step=1
        )

        min_bmi_data = float(df['BMI'].min())
        max_bmi_data = float(df['BMI'].max())
        selected_bmi = st.slider(
            "Select BMI Range",
            min_value = min_bmi_data,
            max_value = max_bmi_data,
            value = (min_bmi_data,max_bmi_data),
            step = 0.1
        )
        min_premium_data = int(df['Premium_Budget'].min())
        max_premium_data = int(df['Premium_Budget'].max())
        selected_prem_range = st.slider(
            "Select Premium Budget Range",
            min_value = min_premium_data,
            max_value = max_premium_data,
            value=(min_premium_data, max_premium_data),
            step=1000
        )
        min_coverage_data = int(df['Coverage_Amount'].min())
        max_coverage_data = int(df['Coverage_Amount'].max())
        selected_coverage_amt = st.slider(
            "Select Coverage Amount",
            min_value = min_coverage_data,
            max_value = max_coverage_data,
            value = (min_coverage_data,max_coverage_data),
            #step = 50000
        )
        
        if st.button("Reset All Filters",type='primary'):
            st.rerun()

    my_columns =[col for col in['City_Type','Gender','Marital_Status','Smoking_Status',
                                'Number_of_Dependents','Alcohol_Consumption','Heart_Disease'
                                ,'Existing_Insurance','Claim_History','Recommended_Plan','Selected_Plan'] 
                                if col in df.columns]
    
    my_cols = [col for col in df.columns if col!= "Customer_ID"]
    selected_column = st.sidebar.radio("Analyze Insurance Dataset  : ",options=my_columns)
    ##########################
    df['Status'] = df['Existing_Insurance'].map({0: 'No_Existing_Insurance',1:'Has_Existing_Insurance'})

    #Data Filtering based on Slider
    filter_df = df[
        (df['Age'] >= Selected_Age[0]) &
        (df['Age'] <= Selected_Age[1]) &
        (df['BMI'] >= selected_bmi[0]) &
        (df['BMI'] <= selected_bmi[1]) &
        (df['Premium_Budget'] >= selected_prem_range[0]) &
        (df['Premium_Budget'] <= selected_prem_range[1]) &
        (df['Coverage_Amount'] >= selected_coverage_amt[0]) &
        (df['Coverage_Amount'] <= selected_coverage_amt[1])
    ]
    tab1,tab2,tab3,tab4 = st.tabs([
                            ":material/bar_chart: Plan Distribution",
                            ":material/pie_chart: Category Breakdown",
                            ":material/scatter_plot: Customer Vs Existing Insurance",
                            ":material/health_and_safety: Health Summary"
                        ])
    
    with tab1:
        with st.container(border=True):
            st.header(f"Distribution Of {selected_column}")
            
            healthinsu_summary = filter_df.groupby(selected_column).agg(
                Total_customer = ('Customer_ID','count'),
                Insurance_Rate = ('Existing_Insurance',lambda x:round(x.mean()*100,2)),
                Claim_Rate = ('Has_Claim', lambda x: round(x.mean()*100,2)),
                Avg_Age = ('Age','mean'),
                Diabetes_Rate = ('Diabetes', lambda x: round(x.mean()*100,2)),
                Avg_Premium = ('Premium_Budget', 'mean'),
                Avg_Coverage = ('Coverage_Amount', 'mean')
            ).reset_index()
            healthinsu_summary['Avg_Age'] = round(healthinsu_summary['Avg_Age'], 1)
            healthinsu_summary['Avg_Premium'] = round(healthinsu_summary['Avg_Premium'], 0)
            healthinsu_summary['Avg_Coverage'] = round(healthinsu_summary['Avg_Coverage'], 0)
            
            #healthinsu_summary['Existing Rate (%)'] = round((healthinsu_summary['sum']/healthinsu_summary['count']) * 100,2)
            #healthinsu_summary.rename(columns={'count':'Total Customer','sum':'Have Insurance'},inplace=True)
            #st.write(healthinsu_summary)
            fig = px.bar(
                healthinsu_summary,
                x=selected_column,
                y='Insurance_Rate',
                text='Insurance_Rate',
                title=f"📊 Insurance Rate (%) by {selected_column}",
                labels={'Insurance_Rate':'Insurance_Rate (%)',selected_column: selected_column},
                color='Insurance_Rate',
                color_continuous_scale=px.colors.sequential.Reds
                )
            st.plotly_chart(fig)
            st.subheader(f"Breakdown of {selected_column}")

            if df[selected_column].dtype == 'object':
                pie_df = df[selected_column].value_counts().reset_index()
                pie_df.columns = [selected_column, 'Count']
                fig1 = px.pie(pie_df, values='Count', names=selected_column, hole=0.4,
                             title=f"{selected_column} Distribution")
                st.plotly_chart(fig1)
            else:
                count_df = df[selected_column].value_counts().reset_index()
                count_df.columns = [selected_column, 'Count']
                fig2 = px.bar(count_df, x=selected_column, y='Count', color='Count',
                             title=f"Distribution of {selected_column}")
                st.plotly_chart(fig2)
    with tab2:
        with st.container(border=True):
            st.subheader("Existing Insurance Pie Chart")
            Exist_df = filter_df[filter_df['Existing_Insurance'] == 1]
            
            #st.write(Exist_df)
            pie_data = Exist_df.groupby(selected_column).size().reset_index(name="Total Loss (Existed)")
            #st.dataframe(pie_data)
            fig = px.pie(
                pie_data,
                values='Total Loss (Existed)',
                names=selected_column,
                hole=0.4,
                color_discrete_sequence=px.colors.sequential.Reds_r
            )
            st.plotly_chart(fig)
    with tab3:
        with st.container(border=True):
            st.subheader(f"Age vs Premium - Colored by BMI")
            summary_df = filter_df.groupby([selected_column,'Status']).size().reset_index(name='Premium_Budget')
            fig3 = px.bar(
                summary_df,
                x=selected_column,
                y='Premium_Budget',
                text='Premium_Budget',
                barmode='group',
                title=f"Existing Insurance by {selected_column}",
                labels={'Insurance_Rate':'Existing_Insurance','Status':'Status'},
                color='Status',
                color_discrete_map={'No_Existing_Insurance':'#2E7D32','Has_Existing_Insurance':'#C62828'}
            )
            st.plotly_chart(fig3)
    with tab4:
        with st.container(border=True):
            st.subheader("📋 Raw Summary")
            st.dataframe(
                healthinsu_summary,
                hide_index=True
            )
view_chart()