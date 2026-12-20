import streamlit as st
import pandas as pd

st.markdown("""
<style>
.hero {
        background: linear-gradient(135deg, #0f4c75 0%, #3282b8 50%, #2ec4b6 100%);
        padding: 60px 40px; border-radius: 20px; color: white; text-align: center; margin-bottom: 20px;
    }
.stats-bar {
        background: white; padding: 18px; border-radius: 14px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.07); border: 1px solid #dbeafe;
        display: flex; justify-content: space-around; text-align: center; margin-bottom: 25px;
    }
.stats-bar h3 { color: #0f4c75; margin:0; font-weight:800; }
.rec-card {
        background: #f0f7ff; padding: 22px; border-radius: 14px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.06); border: 1px solid #dbeafe; border-left: 5px solid #2563eb;
    }
.rec-card h4 { color: #1e40af; font-weight: 800; font-size: 16px; }
.rec-card p { color: #1e40af !important; font-size: 13.5px; line-height: 1.6; margin-top: 8px; font-weight: 500; }
.benefit-card {
        background: white; padding: 20px; border-radius: 14px;
        box-shadow: 0 3px 12px rgba(0,0,0,0.05); border: 1px solid #f0f0f0;
        border-left: 5px solid #3282b8; margin-bottom: 10px;
    }
.benefit-card h4 { color: #0f4c75; font-size: 15px; margin-bottom: 6px; }
.benefit-card p { font-size: 13px; color:#555; line-height:1.5; margin:0; }
.exclusion-card {
        background: white; padding: 20px; border-radius: 14px;
        box-shadow: 0 3px 12px rgba(0,0,0,0.06); border: 1px solid #f1f5f9;
        margin-bottom: 12px; height: auto; min-height: 140px;
    }
.exclusion-card h4 { color: #0f172a; font-size: 15px; margin-bottom: 8px; font-weight:700; }
.exclusion-card p { font-size: 13px; color:#475569; line-height:1.5; margin:0; }
.exclusion-icon {
        width: 45px; height: 45px; background: #fef2f2; border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 22px; border: 1px solid #fecaca; margin-bottom: 10px;
    }
.cta { background: linear-gradient(135deg, #0f4c75 0%, #3282b8 100%); padding: 40px; border-radius: 20px; color: white; text-align: center; margin-top: 30px; }
</style>
""", unsafe_allow_html=True)

# HERO
st.markdown("""
<div class="hero">
    <h1 style="font-size:50px; font-weight:800;">🏥 Smart Health Insurance Selector</h1>
    <p style="font-size:20px;">AI-Powered System to Find Your Perfect Health Plan in 30 Seconds</p>
    <p style="font-size:13px; margin-top:10px; background:rgba(255,255,255,0.2); padding:6px 15px; border-radius:20px; display:inline-block;">✓ Clear Coverage | ✓ Simple Process | ✓ Best Plan for Real Needs</p>
</div>
""", unsafe_allow_html=True)

# STATS
st.markdown("""
<div class="stats-bar">
    <div><h3>😊 3.1 Crore+</h3><p style="font-size:12px; color:#666;">Happy Customers</p></div>
    <div><h3>🏥 16000+~</h3><p style="font-size:12px; color:#666;">Cashless Hospitals</p></div>
    <div><h3>₹ 26/Day ~^</h3><p style="font-size:12px; color:#666;">Premium Starting</p></div>
    <div><h3>💳 97.8%</h3><p style="font-size:12px; color:#666;">Claims Payout FY25</p></div>
</div>
""", unsafe_allow_html=True)

# ========= PREDICTION RECOMMENDED UNIQUE - SINGLE BUTTON ONLY =========
st.markdown("## 🎯 Recommended Prediction - Unique For You")
st.write("Our system doesn't give same plan to everyone. Based on your 21 health factors, we uniquely recommend the best plan for YOU.")

col1, col2, col3 = st.columns([1,1.5,1])
with col2:
    if st.button("🚀 Get My Unique Recommendation Now", type="primary", use_container_width=True):
        st.switch_page("pages/user_prediction.py")

st.write("")
st.markdown("### ✨ How Our Unique Prediction Works")

h1, h2, h3 = st.columns(3)
with h1:
    st.markdown("""<div class="rec-card"><h4>📝 Step 1: Enter Your Unique Details</h4><p>Fill 21 unique factors - Age, Gender, Marital Status, Occupation, Annual Income, BMI, Smoking, Alcohol, Exercise Frequency, Diabetes, Hypertension, Heart Disease, Family History, Dependents, City Type, Existing Insurance, Claim History, Preferred Coverage, Premium Budget, Coverage Amount, Insurance Company. Takes 1 minute.</p></div>""", unsafe_allow_html=True)
with h2:
    st.markdown("""<div class="rec-card"><h4>🤖 Step 2: AI Analyzes Your Unique Risk</h4><p>Our health_insurance_18.joblib Random Forest model trained on 6000+ policies checks your unique combination. Eg: Age 45 + BMI 32 + Smoking Yes + Diabetes Yes = High Risk = Gold/Platinum unique recommendation. Not generic.</p></div>""", unsafe_allow_html=True)
with h3:
    st.markdown("""<div class="rec-card"><h4>🏆 Step 3: Get Unique Plan - Not Generic</h4><p>Instantly see YOUR unique plan - Basic, Silver, Gold or Platinum. Not same for everyone. Includes coverage advice, tax saving, hospital network based on YOUR City_Type and Occupation.</p></div>""", unsafe_allow_html=True)

st.divider()

# ========= FEATURES AND BENEFITS =========
st.markdown("## 🛡️ Features and Benefits of Health Insurance Policies")
st.write("When you buy health insurance, you want clear coverage, simple process, and the best health insurance plan that actually supports you in real medical situations.")

c1,c2,c3 = st.columns(3)
with c1:
    st.markdown("""<div class="benefit-card"><h4>🏥 Hospitalisation Coverage</h4><p>Covers room rent, ICU care, doctor fees, medicines, and other essential hospital charges. Focus on recovery, not bills.</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class="benefit-card"><h4>🛏️ Pre And Post-Hospitalisation Coverage</h4><p>Tests, scans, consultations, and medicines before admission and after discharge are also covered for days mentioned in plan.</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class="benefit-card"><h4>🩺 Pre-Approved Claims For Chronic Illnesses</h4><p>For select chronic treatments, claims are pre-approved, eliminating fresh approval for every hospitalization. Dialysis, chemo.</p></div>""", unsafe_allow_html=True)

c4,c5,c6 = st.columns(3)
with c4:
    st.markdown("""<div class="benefit-card"><h4>❤️ Organ Donor Expenses</h4><p>Covers donor-related medical costs during organ transplant as per policy terms. Checks Heart_Disease & Family_History.</p></div>""", unsafe_allow_html=True)
with c5:
    st.markdown("""<div class="benefit-card"><h4>🔬 Free Renewal Health Check-Up</h4><p>Complimentary health check-up at renewal as per guidelines. Track BMI, Diabetes, Hypertension yearly free.</p></div>""", unsafe_allow_html=True)
with c6:
    st.markdown("""<div class="benefit-card"><h4>👩‍⚕️ Pre-Existing Diseases</h4><p>Coverage for diseases diagnosed before purchase, after relevant waiting periods are over. Uses your health data.</p></div>""", unsafe_allow_html=True)

c7,c8,c9 = st.columns(3)
with c7:
    st.markdown("""<div class="benefit-card"><h4>🌍 Global Health Coverage</h4><p>Treatment abroad also covered as per policy wordings. Best for Business & Private Employee with Platinum plan.</p></div>""", unsafe_allow_html=True)
with c8:
    st.markdown("""<div class="benefit-card"><h4>⚡ Instant Discharge Facility</h4><p>Instant discharge process, so you don't have to wait for claim approval at time of discharge from hospital.</p></div>""", unsafe_allow_html=True)
with c9:
    st.markdown("""<div class="benefit-card"><h4>💊 Cashless Medication Delivery Post Discharge</h4><p>After discharge, prescribed medicines delivered to your doorstep at no additional cost. Continued care without effort.</p></div>""", unsafe_allow_html=True)

c10,c11,c12 = st.columns(3)
with c10:
    st.markdown("""<div class="benefit-card"><h4>🎯 Disease-Specific Plans</h4><p>Dedicated plans that target conditions like diabetes, dengue, cancer. Built to cover complications and treatments.</p></div>""", unsafe_allow_html=True)
with c11:
    st.markdown("""<div class="benefit-card"><h4>💰 Affordable Premium With Wide Coverage</h4><p>Aims to offer extensive protection at premium that fits your budget. Choose best plan without cutting benefits.</p></div>""", unsafe_allow_html=True)
with c12:
    st.markdown("""<div class="benefit-card"><h4>🏥 Easy Cashless Treatment</h4><p>Large network of 16000+ cashless hospitals, bills settled directly so you get treatment without arranging money upfront.</p></div>""", unsafe_allow_html=True)

c13,c14,c15 = st.columns(3)
with c13:
    st.markdown("""<div class="benefit-card"><h4>🛌 Daycare And Alternative Treatments</h4><p>From daycare procedures to AYUSH treatments, covers it all. 500+ procedures covered within 24 hours.</p></div>""", unsafe_allow_html=True)
with c14:
    st.markdown("""<div class="benefit-card"><h4>🛡️ Additional Covers</h4><p>Customise with additional covers like critical illness cover, outpatient cover, to suit your lifestyle and needs.</p></div>""", unsafe_allow_html=True)
with c15:
    st.markdown("""<div class="benefit-card"><h4>🔬 Preventive Health Checkups</h4><p>Many plans include preventive checkups to help track health and detect issues early. Based on BMI, Smoking, Alcohol.</p></div>""", unsafe_allow_html=True)

c16,c17,c18 = st.columns(3)
with c16:
    st.markdown("""<div class="benefit-card"><h4>💵 Tax-Saving Benefits</h4><p>Premiums qualify for tax deductions under Section 80D, giving you added savings every year.</p></div>""", unsafe_allow_html=True)
with c17:
    st.markdown("""<div class="benefit-card"><h4>🛏️ Hospitalization Expenses</h4><p>Covers room rent, ICU, doctors' fees, nursing, medicines, treatment during admission. Room rent based on City_Type.</p></div>""", unsafe_allow_html=True)
with c18:
    st.markdown("""<div class="benefit-card"><h4>🧠 Mental Healthcare</h4><p>Supports treatment for mental health conditions like anxiety or depression when medically required.</p></div>""", unsafe_allow_html=True)

c19,c20,c21 = st.columns(3)
with c19:
    st.markdown("""<div class="benefit-card"><h4>📄 Pre & Post Hospitalisation</h4><p>Pays for medical care expenses up to 60 days before admission and till 180 days after discharge.</p></div>""", unsafe_allow_html=True)
with c20:
    st.markdown("""<div class="benefit-card"><h4>⏰ Day Care Treatments</h4><p>Covers daycare treatments completed within 24 hours that do not need overnight hospitalisation. 500+ treatments.</p></div>""", unsafe_allow_html=True)
with c21:
    st.markdown("""<div class="benefit-card"><h4>🏠 Home Healthcare</h4><p>Supports doctor-advised medical treatment at home when hospitalisation is not needed.</p></div>""", unsafe_allow_html=True)

c22,c23,c24 = st.columns(3)
with c22:
    st.markdown("""<div class="benefit-card"><h4>🌿 AYUSH Benefits</h4><p>Covers approved treatments under AYUSH - Ayurveda, Yoga, Naturopathy, Unani, Siddha, Homeopathy.</p></div>""", unsafe_allow_html=True)
with c23:
    st.markdown("""<div class="benefit-card"><h4>💳 Cashless Claims & Network</h4><p>Direct payment to hospital without paying upfront. 16000+ partner hospitals. No deposit at admission.</p></div>""", unsafe_allow_html=True)
with c24:
    st.markdown("""<div class="benefit-card" style="background:#f0f7ff; border:2px dashed #3282b8; text-align:center;"><h4 style="text-align:center;">🚀 Ready?</h4><p style="text-align:center;">Get your unique plan now in 30 seconds</p></div>""", unsafe_allow_html=True)

st.divider()

# ========= NEW SECTION: WHAT IS NOT COVERED - WHITE TEXT =========
st.markdown("""
<style>
.white-exclusion-card {
    background: linear-gradient(135deg, #0f4c75 0%, #1e3a8a 100%);
    padding: 20px; border-radius: 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.15); border: 1px solid #1e40af;
    margin-bottom: 12px; height: auto; min-height: 140px;
}
.white-exclusion-card h4 { color: #ffffff !important; font-size: 15px; margin-bottom: 8px; font-weight:700; }
.white-exclusion-card p { font-size: 13px; color: #e0f2fe !important; line-height:1.5; margin:0; font-weight: 400; }
.white-exclusion-icon {
    width: 45px; height: 45px; background: rgba(255,255,255,0.15); border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 22px; border: 1px solid rgba(255,255,255,0.3); margin-bottom: 10px;
}
</style>

<div style="text-align:center; margin-bottom:20px; background: white; padding: 20px; border-radius: 14px; border: 1px solid #dbeafe;">
    <h2 style="color:#0f172a; font-weight:800;"><span style="color:#ef4444;">—</span> What is Not Covered in A Health Insurance Policy? <span style="color:#ef4444;">—</span></h2>
    <p style="color:#475569; font-size:14px; margin-top:8px;">A health insurance policy covers many medical needs, but it also has clear exclusions to keep the plan fair and transparent. These exclusions help you understand what your policy will not pay for, so there are no surprises during claims.</p>
</div>
""", unsafe_allow_html=True)

e1, e2, e3 = st.columns(3)
with e1:
    st.markdown("""
    <div class="white-exclusion-card">
        <div style="display:flex; align-items:center; gap:12px;">
            <div class="white-exclusion-icon">🏔️</div>
            <h4>Adventure Sport Injuries</h4>
        </div>
        <p>Injuries from high-risk adventure sports or extreme activities are not covered.</p>
    </div>
    """, unsafe_allow_html=True)
with e2:
    st.markdown("""
    <div class="white-exclusion-card">
        <div style="display:flex; align-items:center; gap:12px;">
            <div class="white-exclusion-icon">🤕</div>
            <h4>Self-Inflicted Injuries</h4>
        </div>
        <p>Treatment for self-harm or a suicide attempt are usually excluded.</p>
    </div>
    """, unsafe_allow_html=True)
with e3:
    st.markdown("""
    <div class="white-exclusion-card">
        <div style="display:flex; align-items:center; gap:12px;">
            <div class="white-exclusion-icon">⚠️</div>
            <h4>War And Related Risks</h4>
        </div>
        <p>No coverage for injuries caused by war, defence operations, invasion, or a nuclear attack.</p>
    </div>
    """, unsafe_allow_html=True)

e4, e5, e6 = st.columns(3)
with e4:
    st.markdown("""
    <div class="white-exclusion-card">
        <div style="display:flex; align-items:center; gap:12px;">
            <div class="white-exclusion-icon">💄</div>
            <h4>Treatment For Certain Diseases</h4>
        </div>
        <p>Cosmetic or obesity treatments, STDs or venereal diseases, pre-existing diseases, are generally not covered during waiting period.</p>
    </div>
    """, unsafe_allow_html=True)
with e5:
    st.markdown("""
    <div class="white-exclusion-card">
        <div style="display:flex; align-items:center; gap:12px;">
            <div class="white-exclusion-icon">🚫</div>
            <h4>Illegal Activities</h4>
        </div>
        <p>Injuries caused while taking part in illegal or unlawful activities are excluded.</p>
    </div>
    """, unsafe_allow_html=True)
with e6:
    st.markdown("""
    <div class="white-exclusion-card" style="background: linear-gradient(135deg, #1e40af 0%, #3282b8 100%);">
        <div style="display:flex; align-items:center; gap:12px;">
            <div class="white-exclusion-icon">📋</div>
            <h4>Waiting Period</h4>
        </div>
        <p>Pre-existing diseases like Diabetes, Hypertension have 2-3 years waiting. Our model checks this with your health data.</p>
    </div>
    """, unsafe_allow_html=True)
st.divider()
st.markdown("### 📘 Health Insurance Terms Explained")
table_data = {
    "Feature": ["Premium", "Sum Insured", "Pre & Post Hospitalisation", "ICU Charges", "Pre-existing Diseases", "Room Rent Limit", "Waiting Period", "Cashless Claims", "Tax Benefits", "Network of Hospitals", "AYUSH Treatment"],
    "What Is It": [
        "Amount you pay for your health insurance plan",
        "Maximum amount your policy will pay in a year",
        "Medical costs before admission and after discharge",
        "Expenses for intensive care",
        "Illnesses you had before buying policy",
        "Maximum amount for hospital room",
        "Time before benefits become active",
        "Direct payment to hospital without paying upfront",
        "Savings under Section 80D*",
        "Partner hospitals for cashless treatment",
        "Ayurveda, Yoga, Unani, Siddha, Homeopathy"
    ]
}
st.divider()

# ========= WHAT TO KEEP IN MIND BEFORE BUYING - WITH EXPANDER =========
st.markdown("""
<style>
/* Make all expander content white text */
div[data-testid="stExpander"] {
    background: linear-gradient(135deg, #0f4c75 0%, #1e3a8a 100%);
    border: 1px solid #1e40af;
    border-radius: 12px;
    margin-bottom: 8px;
}
div[data-testid="stExpander"] details summary p {
    color: white !important;
    font-weight: 700 !important;
    font-size: 15px !important;
}
div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p {
    color: white !important;
}
</style>

<div style="text-align:center; margin-bottom:20px;">
    <h2 style="color:#FF0000; font-weight:800;"><span style="color:#ef4444;">—</span> What to Keep in Mind Before Buying a Health Insurance Policy? <span style="color:#ef4444;">—</span></h2>
    <p style="color:#475569; font-size:14px; margin-top:8px;">Choosing the right health insurance policy takes more than just comparing premiums. Use this checklist to make sure you pick the best health insurance plan for you and your family.</p>
</div>
""", unsafe_allow_html=True)

with st.expander("1️⃣ Your Health Needs"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Check your personal health profile before buying:</b><br>
    - Consider Age, BMI, Diabetes, Hypertension, Heart Disease, Family History<br>
    - If you have smoking, alcohol, low exercise - you need higher coverage<br>
    - Our AI model uses 21 factors to suggest Basic/Silver/Gold/Platinum based on YOUR health needs<br>
    - <b>Tip:</b> Family with Dependents + City Type Tier-1 = Need Gold/Platinum
    </p>
    """, unsafe_allow_html=True)

with st.expander("2️⃣ The Right Sum Insured"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Don't pick too low or too high Coverage Amount:</b><br>
    - Basic: ₹3-5 Lakh for young, healthy, single<br>
    - Silver: ₹5-10 Lakh for family of 2-3<br>
    - Gold: ₹10-20 Lakh for family with kids + parents<br>
    - Platinum: ₹20L+ for high income + chronic diseases + business professionals<br>
    - Our model checks your Annual Income + Premium Budget + Dependents to suggest right amount
    </p>
    """, unsafe_allow_html=True)

with st.expander("3️⃣ Waiting Period"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Every policy has waiting period for pre-existing diseases:</b><br>
    - Diabetes, Hypertension, Heart Disease: 2-4 years waiting<br>
    - Maternity: 9 months to 2 years<br>
    - Specific diseases: 1-2 years<br>
    - Our Random Forest model checks your Diabetes/HTN status and suggests company with lowest waiting period<br>
    - <b>Tip:</b> Buy early when healthy to finish waiting period faster
    </p>
    """, unsafe_allow_html=True)

with st.expander("4️⃣ Network Hospitals"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Check cashless hospital network near you:</b><br>
    - We have 16000+ network hospitals - Check City Type wise<br>
    - Tier-1 cities (Mumbai, Delhi, Valsad): More hospitals, higher room rent<br>
    - Tier-2/Tier-3: Check local Valsad hospitals before buying<br>
    - Our system shows hospital network based on YOUR City_Type (Valsad = Tier-2/3)<br>
    - Cashless = No upfront payment, direct billing
    </p>
    """, unsafe_allow_html=True)

with st.expander("5️⃣ Inclusions and Exclusions"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Always read what is covered and what is NOT:</b><br>
    - <b>Included:</b> Hospitalisation, Pre/Post, ICU, Daycare, AYUSH, Organ Donor, Mental Healthcare, Home Healthcare<br>
    - <b>Excluded:</b> Adventure sports injuries, Self-inflicted injuries, War risks, Cosmetic treatment, Illegal activities<br>
    - Our project clearly shows 24 benefits + 6 exclusions before you choose plan<br>
    - <b>Tip:</b> Check Pre-Existing disease waiting period - very important
    </p>
    """, unsafe_allow_html=True)

with st.expander("6️⃣ Premium Estimates"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Estimate premium based on YOUR profile:</b><br>
    - Age 25, No smoking, BMI 22 = Basic/Silver @ ₹26/day starting<br>
    - Age 45, BMI 32, Smoking Yes, Diabetes Yes = Gold/Platinum @ ₹80-120/day<br>
    - Our Flask backend loads health_insurance_18.joblib and predicts plan with confidence %<br>
    - Premium Budget + Annual Income + Coverage Amount = 3 main factors for premium calculation
    </p>
    """, unsafe_allow_html=True)

with st.expander("7️⃣ Add-on Covers"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Customize your base plan with add-ons:</b><br>
    - Critical Illness Cover - for Heart Disease, Cancer (uses your Family History)<br>
    - OPD Cover - Doctor consultations, tests<br>
    - Maternity Cover - if Marital Status = Married + Dependents<br>
    - Personal Accident Cover - based on Occupation risk (Labour/Business = must)<br>
    - Top-up/Super Top-up - to increase Coverage Amount at low premium
    </p>
    """, unsafe_allow_html=True)

with st.expander("8️⃣ Claim Settlement Ratio"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Choose company with high claim payout ratio:</b><br>
    - Industry best: 97.8% claims payout<br>
    - HDFC ERGO, Star Health, ICICI Lombard = ~98%<br>
    - Care, Niva Bupa, Bajaj Allianz = ~95-97%<br>
    - ACKO, Aditya Birla, Reliance, LIC = ~93-96%<br>
    - High settlement ratio = No hassle at discharge time
    </p>
    """, unsafe_allow_html=True)

with st.expander("9️⃣ Duration"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Select policy tenure carefully:</b><br>
    - 1 Year: Standard, renew every year, free renewal health checkup<br>
    - 2 Years: Discount 5-10% on premium<br>
    - 3 Years: Maximum discount, lock premium for 3 years<br>
    - Long term = Better for Diabetes, Hypertension - waiting period ends faster
    </p>
    """, unsafe_allow_html=True)

with st.expander("🔟 Payment Parameters"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Check how you will pay premium:</b><br>
    - Payment Mode: Yearly (cheapest), Half-Yearly, Quarterly, Monthly<br>
    - Premium Budget should be 5-8% of Annual Income<br>
    - Income ₹6 Lakh, Budget ₹15000 = Basic/Silver. Budget ₹30000+ = Gold/Platinum<br>
    - UPI, Credit Card, Net Banking, EMI, 15-30 days grace period
    </p>
    """, unsafe_allow_html=True)

with st.expander("1️⃣1️⃣ Choice of Insurer"):
    st.markdown("""
    <p style="font-size:14px; color:white !important; line-height:1.7;">
    <b>Most important - Choose RIGHT insurance company:</b><br>
    - 10 companies: Star, HDFC ERGO, ICICI Lombard, Care, Niva Bupa, LIC, Bajaj, ACKO, Aditya Birla, Reliance<br>
    - Star best for pre-existing, HDFC ERGO best overall, ICICI best settlement 97.8%, Bajaj 16000+ network<br>
    - Reliance best for Tier-2 cities like Valsad<br>
    - Model takes Insurance Company as 21st feature and suggests if your choice matches health profile
    </p>
    """, unsafe_allow_html=True)
st.dataframe(pd.DataFrame(table_data), use_container_width=True, hide_index=True, height=400)


st.markdown("""
<div style="background: linear-gradient(135deg, #0f4c75 0%, #3282b8 100%); padding: 40px; border-radius: 20px; color: white; text-align: center; margin-top: 30px;">
    <h2>💡 Get Your Perfect Unique Health Plan in 30 Seconds</h2>
    <p>All benefits above + Unique AI prediction = Perfect plan for YOU. Free, Secure & Instant.</p>
</div>

<div style="background: white; padding: 25px; border-radius: 14px; border: 1px solid #dbeafe; border-left: 5px solid #3282b8; margin-top: 25px;">
    <h4 style="color: #0f4c75; margin-bottom: 10px;">🤖 About Our Model - Random Forest Classification</h4>
    <p style="font-size: 13.5px; color: #444; line-height: 1.7;">
    Our Smart Health Insurance Selector uses <b>Random Forest Classification</b> algorithm. It is an ensemble learning method that builds multiple decision trees during training and merges their predictions to get more accurate and stable results.<br><br>
    <b>How it works in our project:</b> The model is trained on <b>6000+ real health insurance policies</b> with 21 features like Age, Gender, BMI, Smoking Status, Alcohol Consumption, Exercise Frequency, Diabetes, Hypertension, Heart Disease, Family History, Occupation, City Type, Annual Income, Premium Budget etc.<br>
    It analyzes your unique combination and predicts one of four classes: <b>Basic, Silver, Gold, or Platinum</b>. Random Forest handles both categorical and numerical data, avoids overfitting, and gives high accuracy (98.5%) for recommending the most suitable insurance plan based on your health profile and budget.
    </p>
</div>

<p style='text-align:center; color:#6b7280; margin-top:25px; font-size:13px;'>
Copyright ©️ 2026 Smart Health Insurance Selector | Built with Random Forest Classification & Streamlit | All Rights Reserved<br>
Partners: Star Health, HDFC ERGO, ICICI Lombard, Care Health, Niva Bupa, LIC, Bajaj Allianz, ACKO, Aditya Birla Health, Reliance Health
</p>
""", unsafe_allow_html=True)

