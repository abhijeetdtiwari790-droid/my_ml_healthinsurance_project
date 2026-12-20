# pages/buy.py - Buy Module for user_prediction.py -> Dashboard
import streamlit as st
import numpy as np

def buy_page():
    st.set_page_config(page_title="Buy Insurance Plan", layout="wide")

    st.title(":material/shopping_cart: Buy Insurance Plan - Checkout")

    if 'buy_plan' not in st.session_state:
        st.warning("⚠️ No plan selected! Please select plan from Prediction page first.")
        if st.button("Go to Prediction", type="primary"):
            st.switch_page("pages/user_prediction.py")
        return

    buy_plan = st.session_state['buy_plan']
    buy_data = st.session_state['buy_data']
    suggested_company = st.session_state.get('suggested_company', 'HDFC ERGO')
    recommended_plan = st.session_state.get('recommended_plan', buy_plan)
    claim_prob = st.session_state.get('claim_prob', 35)
    age = st.session_state.get('age', 30)
    bmi = st.session_state.get('bmi', 24.5)
    diabetes = st.session_state.get('diabetes', False)
    city = st.session_state.get('city', 'Urban')
    annual_income = st.session_state.get('annual_income', 1500000)

    st.markdown(f"""
    <div style="background:linear-gradient(135deg, #0f4c75 0%, #3282b8 100%); padding:20px; border-radius:14px;">
        <h3 style="color:#ffffff; margin:0;">✅ Selected: {buy_plan} Plan - {suggested_company}</h3>
        <p style="color:#ffffff; margin:6px 0;">Cover: {buy_data['cover']} | AI Recommended: {recommended_plan} | Risk: {claim_prob}%</p>
        <p style="color:#dbeafe; font-size:12px;">Age {age}, BMI {bmi}, Diabetes {diabetes}</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    b1, b2 = st.columns([1.7, 1])

    with b1:
        with st.form("buy_checkout_form"):
            st.subheader(":material/person: Step 1 - Personal Details")
            c1,c2 = st.columns(2)
            with c1:
                fname = st.text_input("Full Name as per PAN *")
                mobile = st.text_input("Mobile Number *")
                pan = st.text_input("PAN Number *")
                nominee = st.text_input("Nominee Name *")
            with c2:
                email = st.text_input("Email ID *")
                dob = st.date_input("DOB")
                aadhaar = st.text_input("Aadhaar Number *")
                relation = st.selectbox("Nominee Relation", ["Spouse", "Father", "Mother", "Son", "Daughter"])

            st.divider()
            st.subheader(":material/tune: Step 2 - Policy Options")
            c3,c4 = st.columns(2)
            with c3:
                duration = st.selectbox("Duration", ["1 Year", "2 Years - 5% OFF", "3 Years - 10% OFF"])
                payment = st.selectbox("Payment Mode", ["Yearly", "Half-Yearly", "Quarterly", "Monthly"])
            with c4:
                addons = st.multiselect("Add-ons", ["Critical Illness (+₹2,500)", "OPD Cover (+₹1,500)", "Maternity (+₹3,000)", "Personal Accident (+₹1,000)"])

            agree = st.checkbox("I declare details are true and agree to medical checkup if required *")
            pay_now = st.form_submit_button(":material/payments: PAY & BUY POLICY NOW", type="primary", use_container_width=True)

            if pay_now:
                if not fname or not mobile or not pan or not email:
                    st.error("Fill all * fields")
                elif not agree:
                    st.error("Please agree to Terms")
                else:
                    st.session_state['payment_done'] = True
                    st.session_state['pay_details'] = {
                        "fname": fname, "email": email, "mobile": mobile,
                        "duration": duration, "payment": payment, "addons": addons
                    }
                    st.rerun()

    with b2:
        st.subheader(":material/receipt: Price Breakdown")
        yearly = buy_data['yearly']

        if 'pay_details' not in st.session_state or not st.session_state.get('payment_done'):
            addons_price = 0
            gst = yearly * 0.18
            total = yearly + gst
            duration_val = "1 Year"
            payment_val = "Yearly"
        else:
            addons_price = 0
            for a in st.session_state['pay_details']['addons']:
                if "2,500" in a: addons_price+=2500
                elif "1,500" in a: addons_price+=1500
                elif "3,000" in a: addons_price+=3000
                elif "1,000" in a: addons_price+=1000
            gst = (yearly + addons_price) * 0.18
            total = yearly + addons_price + gst
            duration_val = st.session_state['pay_details']['duration']
            payment_val = st.session_state['pay_details']['payment']

        tax_save = yearly * 0.15

        st.markdown(f"""
        <div style="background:#ffffff; padding:20px; border-radius:14px; border:1.5px solid #cbd5e1;">
            <p style="color:#0f172a; font-size:13px; margin:0; font-weight:600; line-height:1.6;">
            <span style="color:#334155;">Plan:</span> <b style="color:#0f172a;">{buy_plan}</b><br>
            <span style="color:#334155;">Company:</span> <b style="color:#0f172a;">{suggested_company}</b><br>
            <span style="color:#334155;">Cover:</span> <b style="color:#0f172a;">{buy_data['cover']}</b>
            </p>
            <hr style="margin:12px 0;">
            <p style="color:#0f172a; font-size:14px; margin:0; line-height:2.0; font-weight:600;">
            <span style="color:#334155;">Base Premium:</span> <b style="color:#1e40af; font-size:16px;">₹{yearly:,}</b><br>
            <span style="color:#334155;">Add-ons:</span> <b style="color:#1e40af; font-size:16px;">₹{addons_price:,}</b><br>
            <span style="color:#334155;">GST 18%:</span> <b style="color:#1e40af; font-size:16px;">₹{gst:,.0f}</b>
            </p>
            <hr style="margin:12px 0; border-color:#cbd5e1;">
            <p style="margin:0;">
            <b style="font-size:23px; color:#1e40af;">Total: ₹{total:,.0f}</b><br>
            <span style="color:#15803d; font-weight:700;">✓ Tax Saving 80D: -₹{tax_save:,.0f}</span>
            </p>
            <div style="margin-top:14px;">
                <span style="background:#dbeafe; padding:8px 14px; border-radius:10px; font-size:12px; color:#1e40af; font-weight:700;">🏥 16000+ Hospitals | ✅ Claim 97.8%</span>
            </div>
            <div style="margin-top:10px;">
                <span style="background:#f0fdf4; padding:6px 12px; border-radius:8px; font-size:11px; color:#0f172a; font-weight:600;">{payment_val} | {duration_val}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.caption(f"City: {city} | Income: ₹{annual_income:,}")

    if 'payment_done' in st.session_state and st.session_state['payment_done']:
        st.divider()
        st.balloons()
        policy_no = f"{suggested_company[:4].upper()}-{buy_plan[:4].upper()}-2026-{np.random.randint(10000,99999)}"
        st.success(f"""
        🎉 **Policy Issued Successfully!**
        **Policy No:** {policy_no}
        **Plan:** {buy_plan} | **Company:** {suggested_company}
        **Holder:** {st.session_state['pay_details']['fname']} | **Email:** {st.session_state['pay_details']['email']}
        **Cover:** {buy_data['cover']} | **Duration:** {st.session_state['pay_details']['duration']}
        """)
        c1,c2,c3 = st.columns(3)
        with c1:
            if st.button("📄 Download PDF", use_container_width=True):
                st.info("PDF Downloaded (Demo)")
        with c2:
            if st.button("📧 Email Policy", use_container_width=True):
                st.info(f"Sent to {st.session_state['pay_details']['email']}")
        with c3:
            if st.button("Home", type="primary", use_container_width=True):
                for k in list(st.session_state.keys()):
                    if k in ['buy_plan','payment_done','pay_details','buy_data']:
                        del st.session_state[k]
                st.switch_page("D:/ABHIJEET/ABHIJEET/Healthinsuranceplan/frantend/pages/user_home.py")

buy_page()