import streamlit as st

st.markdown("""
<style>
.hero-blue {
    background: linear-gradient(135deg, #0f4c75 0%, #3282b8 50%, #2ec4b6 100%);
    padding: 50px 40px; border-radius: 20px; color: white; text-align: center; margin-bottom: 25px;
}
.team-card {
    background: white; padding: 22px; border-radius: 16px; 
    box-shadow: 0 4px 20px rgba(15,76,117,0.08); border: 1px solid #dbeafe;
    text-align: center; border-top: 5px solid #3282b8;
    height: auto; min-height: 320px; overflow: visible;
}
.team-card h3 { color: #0f4c75; margin-bottom: 5px; font-size: 18px; }
.team-card p { color: #64748b; font-size: 13px; margin:0; line-height: 1.5; word-wrap: break-word; white-space: normal; }
.info-card {
    background: white; padding: 22px; border-radius: 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.05); border: 1px solid #f0f0f0; border-left: 5px solid #3282b8;
    height: auto; overflow: visible;
}
.info-card p { white-space: normal; word-wrap: break-word; }
.tech-badge {
    background: #f0f7ff; color: #1e40af; padding: 5px 10px; border-radius: 20px;
    font-size: 11px; font-weight: 600; border: 1px solid #dbeafe; display: inline-block; margin: 3px;
}
.user-circle {
    width: 70px; height: 70px; background: #f0f7ff; border: 3px solid #3282b8;
    border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 36px; margin: 0 auto 12px auto;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-blue">
    <h1 style="font-size:48px; font-weight:800;">📘 About Our Project</h1>
    <p style="font-size:18px; margin-top:10px;">Smart Health Insurance Selector - AI Powered Recommendation System</p>
    <p style="font-size:13px; background: rgba(255,255,255,0.2); padding:6px 15px; border-radius:20px; display:inline-block; margin-top:10px;">Group Project | Random Forest Classification | Streamlit + Flask</p>
</div>
""", unsafe_allow_html=True)

st.markdown("## 🎯 Project Overview")
c1, c2 = st.columns([1.5, 1])
with c1:
    st.markdown("""
    <div class="info-card">
    <p style="font-size:14px; color:#334155; line-height:1.7; white-space: normal;">
    The <b>Smart Health Insurance Selector</b> is an intelligent system that recommends the most suitable health insurance plan based on a user's personal health profile.<br><br>
    Many people get confused while choosing between Basic, Silver, Gold, and Platinum plans. Our system solves this by analyzing <b>21 unique factors</b> including Age, Gender, BMI, Smoking, Alcohol, Exercise, Diabetes, Hypertension, Heart Disease, Family History, Occupation, City Type, Annual Income, Premium Budget, Coverage Amount, Dependents, Existing Insurance, Claim History, Preferred Coverage and Insurance Company.<br><br>
    We used <b>Random Forest Classification</b> - an ensemble learning algorithm that builds multiple decision trees and combines their output for highly accurate prediction. Trained on 6000+ real insurance policies with 98.5% accuracy.
    </p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card" style="background:#f0f7ff;">
    <h4 style="color:#0f4c75;">✨ Key Highlights</h4>
    <p style="font-size:13px; color:#334155; line-height:1.8; white-space: normal;">
    ✓ 21 Health & Financial Features<br>
    ✓ 4 Plan Prediction - Basic, Silver, Gold, Platinum<br>
    ✓ 10 Insurance Companies Supported<br>
    ✓ Occupation Based Risk Analysis<br>
    ✓ City Type Based Cost Calculation<br>
    ✓ Unique For Every User - Not Generic<br>
    ✓ Instant Prediction in 30 Seconds<br>
    ✓ Free, Secure, AI-Powered
    </p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown("## 👨‍💻 Our Team - Group Members")
st.write("This project is developed as a group effort by 3 members:")

t1, t2, t3 = st.columns(3)
with t1:
    st.markdown("""
    <div class="team-card">
        <div class="user-circle">👤</div>
        <h3>Manthan Prajapati</h3>
        <p><b>ML Model & Flask Backend Developer</b></p>
        <p style="margin-top:8px;">Built Random Forest model, trained on 6000+ policies, created Flask backend and model integration with health_insurance_18.joblib</p>
        <div style="margin-top:10px;"><span class="tech-badge">Python</span> <span class="tech-badge">Random Forest</span> <span class="tech-badge">Flask</span></div>
    </div>
    """, unsafe_allow_html=True)

with t2:
    st.markdown("""
    <div class="team-card">
        <div class="user-circle">👤</div>
        <h3>Sairaj More</h3>
        <p><b>Frontend & UI/UX Designer</b></p>
        <p style="margin-top:8px;">Designed Streamlit frontend, Home page with blue theme, prediction page, features & benefits cards, responsive layout</p>
        <div style="margin-top:10px;"><span class="tech-badge">Streamlit</span> <span class="tech-badge">UI/UX</span> <span class="tech-badge">HTML/CSS</span></div>
    </div>
    """, unsafe_allow_html=True)

with t3:
    st.markdown("""
    <div class="team-card">
        <div class="user-circle">👤</div>
        <h3>Abhijeet Tiwari</h3>
        <p><b>Data Analyst & Testing</b></p>
        <p style="margin-top:8px;">Collected and cleaned dataset, performed EDA, feature engineering of 21 columns, tested model accuracy, documentation and presentation</p>
        <div style="margin-top:10px;"><span class="tech-badge">Pandas</span> <span class="tech-badge">EDA</span> <span class="tech-badge">Testing</span></div>
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown("## 🛠️ Tech Stack Used")

c1,c2,c3,c4 = st.columns(4)
with c1:
    st.markdown("""<div class="info-card"><h4 style="color:#0f4c75;">🤖 ML</h4><p style="font-size:13px; color:#555; white-space: normal;">Random Forest<br>Scikit-Learn<br>health_insurance_18.joblib<br>Train Test Split<br>Label Encoding</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class="info-card"><h4 style="color:#0f4c75;">🖥️ Frontend</h4><p style="font-size:13px; color:#555; white-space: normal;">Streamlit<br>HTML & CSS<br>Blue Theme<br>Responsive Cards<br>Progress Bars</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class="info-card"><h4 style="color:#0f4c75;">⚙️ Backend</h4><p style="font-size:13px; color:#555; white-space: normal;">Flask<br>Flask REST API<br>Flask CORS<br>JSON Request<br>21 Inputs</p></div>""", unsafe_allow_html=True)
with c4:
    st.markdown("""<div class="info-card"><h4 style="color:#0f4c75;">📊 Data</h4><p style="font-size:13px; color:#555; white-space: normal;">Pandas, NumPy<br>6000+ Dataset<br>21 Features<br>4 Classes<br>98.5% Accuracy</p></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("## 📋 Features Covered")
f1,f2 = st.columns(2)
with f1:
    st.markdown("""
    <div class="info-card">
    <h4 style="color:#0f4c75;">🏥 Insurance Features</h4>
    <p style="font-size:13px; color:#555; line-height:1.6; white-space: normal;">
    1. Hospitalisation Coverage<br>
    2. Pre & Post Hospitalisation<br>
    3. Pre-Approved Chronic Claims<br>
    4. Organ Donor Expenses<br>
    5. Free Renewal Check-Up<br>
    6. Pre-Existing Diseases<br>
    7. Global Health Coverage<br>
    8. Instant Discharge<br>
    9. Cashless Medication Delivery<br>
    10. Disease-Specific Plans<br>
    11. Affordable Premium<br>
    12. Easy Cashless Treatment + More
    </p>
    </div>
    """, unsafe_allow_html=True)
with f2:
    st.markdown("""
    <div class="info-card">
    <h4 style="color:#0f4c75;">🎯 Model Features (21)</h4>
    <p style="font-size:13px; color:#555; line-height:1.6; white-space: normal;">
    Personal: Age, Gender, Marital Status, BMI<br>
    Lifestyle: Smoking, Alcohol, Exercise<br>
    Health: Diabetes, Hypertension, Heart Disease, Family History<br>
    Professional: Occupation, Income, City Type<br>
    Family: Dependents<br>
    Insurance: Existing Insurance, Claim History, Coverage, Budget, Amount, Company
    </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown("## 🏆 Project Workflow")
st.markdown("""
<div class="info-card" style="border-left: 5px solid #2ec4b6;">
<p style="font-size:14px; color:#334155; line-height:1.8; white-space: normal;">
<b>Step 1:</b> User visits Home Page - Sees hero, stats, Recommended Prediction with single button, How it Works, Features & Benefits<br><br>
<b>Step 2:</b> Clicks "Get My Unique Recommendation Now" → Goes to User Prediction Page → Fills 21 details → Submits to Flask API<br><br>
<b>Step 3:</b> Flask Backend receives JSON data → Loads Random Forest model (health_insurance_18.joblib) → Encodes categorical values → Predicts → Returns Basic/Silver/Gold/Platinum<br><br>
<b>Step 4:</b> Frontend shows unique result - Plan name, Coverage suggestion, Why this plan for YOU, Tax benefits, Hospital network
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(135deg, #0f4c75 0%, #3282b8 100%); padding: 35px; border-radius: 20px; color: white; text-align: center; margin-top: 30px;">
    <h3>Thank You</h3>
    <p>This project is built for educational purpose - demonstrating use of Random Forest Classification with Flask & Streamlit.</p>
    <p style="margin-top:15px; font-size:13px; opacity:0.9;">Team: Manthan Prajapati | Sairaj More | Abhijeet Tiwari</p>
    <p style="font-size:12px; margin-top:10px; opacity:0.8;">Copyright ©️ 2026 Smart Health Insurance Selector | Built with Random Forest Classification, Flask & Streamlit | All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)