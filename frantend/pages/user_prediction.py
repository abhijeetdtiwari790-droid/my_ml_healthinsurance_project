# pages/user_prediction.py - Prediction + View Plans (Buy moved to buy.py)
import streamlit as st
import pandas as pd
import numpy as np
import time

def user_prediction():
    st.set_page_config(page_title="Health Insurance Plan Suggestion", layout="wide")

    st.title(":material/health_and_safety: Health Insurance Plan Suggestion & Prediction")
    st.caption("Fill details to get AI Recommended Plan + Premium")
    st.progress(0.25, text="Step 1 of 4: Personal Details")

    with st.sidebar:
        st.header(":material/health_and_safety: Health Insurance AI")
        st.radio("Menu", [
            ":material/dashboard: Dashboard",
            ":material/psychology: AI Prediction",
            ":material/shield: My Policies"
        ], index=1)

    with st.form("prediction_form"):
        st.subheader(":material/person: Step 1 - Personal Details")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            age = st.slider(":material/cake: Age", 18, 70, 30)
            gender = st.selectbox(":material/person: Gender", ["Male", "Female"])
        with col2:
            marital = st.selectbox(":material/people: Marital_Status", ["Single", "Married"])
            occupation = st.selectbox(":material/work: Occupation",
                ["Engineer", "Govt Employee", "Teacher", "Private Employee", "Farmer", "Doctor", "Business", "Other"])
        with col3:
            annual_income = st.number_input(":material/payments: Annual_Income", 200000, 3000000, 1500000, step=50000)
            dependents = st.number_input(":material/people: Number_of_Dependents", 0, 6, 2)
        with col4:
            city = st.selectbox(":material/location_city: City_Type", ["Urban", "Semi-Urban", "Rural"])

        st.divider()
        st.progress(0.5, text="Step 2 of 4: Health & Lifestyle")
        st.subheader(":material/medical_services: Step 2 - Health & Lifestyle")
        col5, col6, col7, col8 = st.columns(4)
        with col5:
            bmi = st.slider(":material/monitor_weight: BMI", 15.0, 45.0, 24.5, 0.1)
            exercise = st.selectbox(":material/fitness_center: Exercise_Frequency", ["Low", "Medium", "High"])
        with col6:
            smoking = st.selectbox(":material/smoking_rooms: Smoking_Status", ["No", "Yes"])
            alcohol = st.selectbox(":material/wine_bar: Alcohol_Consumption", ["No", "Yes"])
        with col7:
            diabetes = st.toggle(":material/bloodtype: Diabetes", False)
            hypertension = st.toggle(":material/heart_broken: Hypertension", False)
        with col8:
            heart = st.toggle(":material/ecg: Heart_Disease", False)
            family_hist = st.toggle(":material/family_restroom: Family_History", False)

        st.divider()
        st.progress(0.75, text="Step 3 of 4: Insurance Preferences")
        st.subheader(":material/shield: Step 3 - Insurance Preferences")
        col9, col10, col11, col12 = st.columns(4)
        with col9:
            existing = st.selectbox(":material/verified_user: Existing_Insurance", ["No", "Yes"])
            claim_hist = st.slider(":material/report: Claim_History", 0, 5, 0)
        with col10:
            preferred = st.selectbox(":material/tune: Preferred_Coverage", ["Individual", "Family", "Senior Citizen"])
            premium_budget = st.number_input(":material/currency_rupee: Premium_Budget", 5000, 50000, 25000, step=1000)
        with col11:
            coverage_amt = st.number_input(":material/umbrella: Coverage_Amount", 200000, 5000000, 1000000, step=100000)
        with col12:
            st.metric(":material/info:", "We'll suggest best Insurance_Company")

        st.divider()
        submitted = st.form_submit_button(":material/auto_awesome: GET PLAN RECOMMENDATION", use_container_width=True, type="primary")

    if submitted:
        with st.spinner("Analyzing Data"):
            time.sleep(2)
        st.progress(1.0, text="Step 4 of 4: Results")
        st.success("Analysis User Data")
        progress = st.progress(0,text='Starting...')
        status = st.empty()
        for i in range(1,101):
            time.sleep(0.02)
            progress.progress(i,text=f'Progressing row {i}/100')
            if i%20==0:
                status.write(f"checkpoint {i}")
        status.success("Model Loaded Successfully")
        with st.status("Running Analysis...",expanded=True) as s:
            time.sleep(1)
            s.update(label='Analysis Completed',state='complete')

        risk_score = 0
        if age > 50: risk_score += 20
        elif age > 35: risk_score += 10
        if bmi > 30: risk_score += 15
        elif bmi > 25: risk_score += 8
        if smoking == "Yes": risk_score += 12
        if alcohol == "Yes": risk_score += 6
        if exercise == "Low": risk_score += 8
        if diabetes: risk_score += 15
        if hypertension: risk_score += 12
        if heart: risk_score += 20
        if family_hist: risk_score += 10
        risk_score += claim_hist * 5
        claim_prob = min(risk_score, 85)
        if claim_prob < 20: risk_level = "LOW"
        elif claim_prob < 45: risk_level = "MEDIUM"
        else: risk_level = "HIGH"

        if claim_prob < 20 and premium_budget < 15000:
            recommended_plan = "Basic"
        elif claim_prob < 45 and premium_budget < 35000:
            recommended_plan = "Silver"
        elif claim_prob < 65:
            recommended_plan = "Gold"
        else:
            recommended_plan = "Platinum"

        companies = {
            "Basic": ["ACKO", "Niva Bupa"],
            "Silver": ["Star Health", "ICICI Lombard", "Bajaj Allianz"],
            "Gold": ["Aditya Birla Health", "HDFC ERGO", "Reliance Health"],
            "Platinum": ["LIC", "Care Health"]
        }
        suggested_company = np.random.choice(companies[recommended_plan])
        base_premium = premium_budget
        if risk_level == "MEDIUM": base_premium *= 1.2
        if risk_level == "HIGH": base_premium *= 1.5

        st.session_state['recommended_plan'] = recommended_plan
        st.session_state['suggested_company'] = suggested_company
        st.session_state['base_premium'] = base_premium
        st.session_state['claim_prob'] = claim_prob
        st.session_state['risk_level'] = risk_level
        st.session_state['coverage_amt'] = coverage_amt
        st.session_state['premium_budget'] = premium_budget
        st.session_state['age'] = age
        st.session_state['bmi'] = bmi
        st.session_state['diabetes'] = diabetes
        st.session_state['smoking'] = smoking
        st.session_state['city'] = city
        st.session_state['annual_income'] = annual_income
        st.session_state['prediction_data'] = {
            "Age": age, "Gender": gender, "Marital_Status": marital, "Occupation": occupation,
            "Annual_Income": annual_income, "BMI": bmi, "Smoking_Status": smoking,
            "Alcohol_Consumption": alcohol, "Exercise_Frequency": exercise, "Diabetes": "Yes" if diabetes else "No",
            "Hypertension": "Yes" if hypertension else "No", "Heart_Disease": "Yes" if heart else "No",
            "Family_History": "Yes" if family_hist else "No", "Number_of_Dependents": dependents,
            "City_Type": city, "Existing_Insurance": existing, "Claim_History": claim_hist,
            "Preferred_Coverage": preferred, "Premium_Budget": premium_budget, "Coverage_Amount": coverage_amt,
            "Insurance_Company": suggested_company, "Recommended_Plan": recommended_plan, "Selected_Plan": ""
        }

    if 'recommended_plan' in st.session_state:
        recommended_plan = st.session_state['recommended_plan']
        suggested_company = st.session_state['suggested_company']
        base_premium = st.session_state['base_premium']
        claim_prob = st.session_state['claim_prob']
        risk_level = st.session_state['risk_level']
        coverage_amt = st.session_state['coverage_amt']

        st.subheader(":material/insights: Your AI Recommendation")
        res1, res2, res3, res4 = st.columns(4)
        with res1:
            st.metric(f":material/trending_up: Claim Risk", f"{claim_prob}%", delta=f"{risk_level} Risk")
        with res2:
            st.metric(f":material/shield: Recommended_Plan", recommended_plan)
        with res3:
            st.metric(f":material/business: Insurance_Company", suggested_company)
        with res4:
            st.metric(f":material/payments: Estimated Premium", f"₹ {int(base_premium):,} /yr")
        st.metric(f":material/umbrella: Suggested Coverage", f"₹ {coverage_amt:,}")

        st.divider()
        st.subheader(":material/view_list: View All Plans - Compare & Choose")
        st.caption(f"Your AI suggests **{recommended_plan}** but you can view and buy any plan")

        plans_data = {
            "Basic": {"cover": "₹3-5 Lakh", "per_day": "₹26/day", "yearly": 9490, "benefits": "Hospital + Pre/Post 60/180 + Free Health Checkup", "best_for": "Young, Healthy, Single, Low Risk"},
            "Silver": {"cover": "₹5-10 Lakh", "per_day": "₹45/day", "yearly": 16425, "benefits": "Basic + Daycare 500+ + AYUSH + Organ Donor", "best_for": "Family 2-3, Medium Risk"},
            "Gold": {"cover": "₹10-20 Lakh", "per_day": "₹78/day", "yearly": 28470, "benefits": "Silver + Global Coverage + Mental Healthcare", "best_for": "Family with Kids + Parents, High Risk"},
            "Platinum": {"cover": "₹20L+", "per_day": "₹120/day", "yearly": 43800, "benefits": "Gold + Home Healthcare + Cashless Medicine + Chronic Claims", "best_for": "Senior, Diabetes/Heart, Business"}
        }

        cols = st.columns(4)
        for idx, (pname, pdata) in enumerate(plans_data.items()):
            with cols[idx]:
                is_rec = (pname == recommended_plan)
                border = "2.5px solid #2563eb" if is_rec else "1.5px solid #cbd5e1"
                bg = "#eff6ff" if is_rec else "#ffffff"
                badge = "⭐ YOUR AI PLAN" if is_rec else ""

                st.markdown(f"""
                <div style="background:{bg}; padding:16px; border-radius:14px; border:{border}; min-height:300px;">
                    <p style="background:#2563eb; color:#ffffff; padding:4px 10px; border-radius:20px; font-size:10px; display:inline-block; font-weight:800;">{badge}</p>
                    <h4 style="color:#0f172a; margin:10px 0 4px 0; font-weight:800;">{pname}</h4>
                    <h5 style="color:#1e40af; margin:4px 0; font-weight:700;">{pdata['cover']}</h5>
                    <p style="font-weight:900; font-size:19px; color:#0f172a; margin:6px 0;">{pdata['per_day']}</p>
                    <p style="font-size:13px; color:#0f172a; font-weight:700;">₹{pdata['yearly']:,}/yr</p>
                    <p style="font-size:11px; color:#0f172a; line-height:1.4; font-weight:500;">✓ {pdata['benefits']}</p>
                    <p style="font-size:10px; color:#1e40af; font-weight:600;"><i>Best for: {pdata['best_for']}</i></p>
                </div>
                """, unsafe_allow_html=True)

                with st.expander(f"Details - {pname}"):
                    st.write(f"**{pname} - {suggested_company}**")
                    st.write(f"Cover: {pdata['cover']}")
                    st.write(f"Premium: ₹{pdata['yearly']:,}/yr")
                    st.write(f"Benefits: {pdata['benefits']}")
                    st.write("Exclusions: Adventure sports, Self-inflicted, War, Cosmetic")
                    st.write("Waiting: 2-4 yrs for Diabetes/HTN, 9 months maternity")
                    st.write("Network: 16000+ hospitals | Claim Ratio: 97.8%")
                    st.write(f"Why {'NOT ' if not is_rec else ''}for you? Risk {claim_prob}% + Budget ₹{st.session_state['premium_budget']}")

                # NEW - REDIRECT TO BUY.PY
                if st.button(f":material/shopping_cart: Buy {pname}", key=f"buy_{pname}", type="primary" if is_rec else "secondary", use_container_width=True):
                    st.session_state['buy_plan'] = pname
                    st.session_state['buy_data'] = pdata
                    st.switch_page("pages/buy.py")

        with st.expander(":material/download: View Your Submitted Data"):
            st.json(st.session_state['prediction_data'])
            if st.button("Save Prediction to CSV"):
                new_df = pd.DataFrame([st.session_state['prediction_data']])
                try:
                    new_df.to_csv("user_predictions.csv", mode='a', header=False, index=False)
                except:
                    new_df.to_csv("user_predictions.csv", index=False)
                st.success("Saved to user_predictions.csv!")

        with st.expander(":material/lightbulb: Why this plan?"):
            st.write(f"- **Risk {st.session_state['claim_prob']}%**: Based on Age {st.session_state['age']}, BMI {st.session_state['bmi']}, Diseases")
            st.write(f"- **Plan {recommended_plan}**: Matches Budget ₹{st.session_state['premium_budget']} and Coverage ₹{coverage_amt}")
            st.write(f"- **Company {suggested_company}**: Top provider for {recommended_plan} plans")

    st.divider()
    st.caption(":material/info: Disclaimer: AI suggestion only. Final premium depends on medical checkup.")

user_prediction()