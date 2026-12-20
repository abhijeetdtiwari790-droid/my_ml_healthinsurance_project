import streamlit as st

st.markdown("""
<style>
.hero-blue {
    background: linear-gradient(135deg, #0f4c75 0%, #3282b8 50%, #2ec4b6 100%);
    padding: 50px 40px; border-radius: 20px; color: white; text-align: center; margin-bottom: 25px;
}
.contact-card {
    background: white; padding: 25px; border-radius: 16px; 
    box-shadow: 0 4px 20px rgba(15,76,117,0.08); border: 1px solid #dbeafe;
    text-align: left; border-left: 5px solid #3282b8;
    height: auto; overflow: visible;
}
.contact-card h3 { color: #0f4c75; margin-bottom: 10px; }
.contact-card p { color: #475569; font-size: 14px; line-height: 1.7; margin: 4px 0; white-space: normal; word-wrap: break-word; }
.user-circle {
    width: 70px; height: 70px; background: #f0f7ff; border: 3px solid #3282b8;
    border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 36px; margin-bottom: 15px;
}
.info-card {
    background: white; padding: 22px; border-radius: 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.05); border: 1px solid #f0f0f0; border-left: 5px solid #3282b8;
}
.contact-btn {
    background: #f0f7ff; color: #0f4c75; padding: 8px 14px; border-radius: 10px;
    font-size: 13px; font-weight: 600; border: 1px solid #dbeafe; display: inline-block; margin: 4px 0;
    width: 100%; text-align: left;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-blue">
    <h1 style="font-size:48px; font-weight:800;">📞 Contact Us</h1>
    <p style="font-size:18px; margin-top:10px;">Get in Touch with Our Team - Smart Health Insurance Selector</p>
    <p style="font-size:13px; background: rgba(255,255,255,0.2); padding:6px 15px; border-radius:20px; display:inline-block; margin-top:10px;">We are here to help you</p>
</div>
""", unsafe_allow_html=True)

st.markdown("## 👥 Our Team Contacts")
st.write("Feel free to contact any team member for project queries, support, or collaboration.")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="contact-card">
        <div class="user-circle">👤</div>
        <h3>Abhijeet D. Tiwari</h3>
        <p><b>Role:</b> Data Analyst & Testing</p>
        <div style="margin-top:15px;">
            <div class="contact-btn">📧 abhijeetdtiwari101@gmail.com</div>
            <div class="contact-btn">📱 9099309141</div>
            <div class="contact-btn">📍 Mograwadi, Valsad</div>
        </div>
        <p style="margin-top:12px; font-size:12px; color:#64748b;">For dataset queries, model accuracy, documentation</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="contact-card">
        <div class="user-circle">👤</div>
        <h3>Manthan Prajapati</h3>
        <p><b>Role:</b> ML Model & Flask Backend</p>
        <div style="margin-top:15px;">
            <div class="contact-btn">📧 manthanprajapatip100@gmail.com</div>
            <div class="contact-btn">📱 8799445832</div>
            <div class="contact-btn">📍 Atul Parnera, Valsad</div>
        </div>
        <p style="margin-top:12px; font-size:12px; color:#64748b;">For ML model, Flask API, backend integration</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="contact-card">
        <div class="user-circle">👤</div>
        <h3>Sairaj A. More</h3>
        <p><b>Role:</b> Frontend & UI/UX Designer</p>
        <div style="margin-top:15px;">
            <div class="contact-btn">📧 sairajmore54321@gmail.com</div>
            <div class="contact-btn">📱 9173335812</div>
            <div class="contact-btn">📍 Abrama, Valsad</div>
        </div>
        <p style="margin-top:12px; font-size:12px; color:#64748b;">For frontend, Streamlit UI, design queries</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("## 📩 Send Us a Message")

col1, col2 = st.columns([1.2, 1])

with col1:
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        subject = st.selectbox("Subject", ["Project Query", "Model Help", "Frontend Issue", "Collaboration", "Other"])
        message = st.text_area("Your Message", height=120)
        submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)
        if submitted:
            st.success(f"Thanks {name}! Your message about '{subject}' has been received. We will contact you at {email} soon.")
            st.balloons()

with col2:
    st.markdown("""
    <div class="info-card">
        <h4 style="color:#0f4c75;">🏥 Project Info</h4>
        <p style="font-size:13px; color:#555; line-height:1.7; white-space: normal;">
        <b>Project:</b> Smart Health Insurance Selector<br>
        <b>Tech:</b> Random Forest + Flask + Streamlit<br>
        <b>Model:</b> health_insurance_18.joblib<br>
        <b>Accuracy:</b> 98.5%<br>
        <b>Features:</b> 21 health factors<br>
        <b>Plans:</b> Basic, Silver, Gold, Platinum<br>
        <b>Location:</b> Valsad, Gujarat
        </p>
    </div>
    <div class="info-card" style="margin-top:15px; background:#f0f7ff;">
        <h4 style="color:#0f4c75;">⏰ Available Time</h4>
        <p style="font-size:13px; color:#555; line-height:1.7;">
        Monday - Saturday: 10 AM - 6 PM<br>
        Sunday: Closed<br><br>
        <b>Response Time:</b> Within 24 hours<br>
        <b>Support:</b> Email & Phone
        </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown("## 📍 Our Location - Valsad, Gujarat")

m1, m2 = st.columns([1.5, 1])
with m1:
    st.markdown("""
    <div class="info-card" style="border-left: 5px solid #2ec4b6;">
    <p style="font-size:14px; color:#334155; line-height:1.8;">
    <b>All 3 members from Valsad District:</b><br><br>
    📍 <b>Abhijeet D. Tiwari</b> - Mograwadi, Valsad<br>
    📍 <b>Manthan Prajapati</b> - Atul Parnera, Valsad<br>
    📍 <b>Sairaj A. More</b> - Abrama, Valsad<br><br>
    We are students working on AI/ML project to demonstrate real-world application of Random Forest Classification in Health Insurance domain using Flask & Streamlit.
    </p>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #0f4c75 0%, #3282b8 100%); padding: 25px; border-radius: 14px; color: white; text-align: center;">
        <h4>💬 Quick Contact</h4>
        <p style="font-size:13px; margin-top:10px; line-height:1.8;">
        📧 Email us anytime<br>
        📱 Call for urgent queries<br>
        📍 Valsad, Gujarat, India<br><br>
        <b>Team Email:</b><br>
        smarthealthselector2026@gmail.com
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(135deg, #0f4c75 0%, #3282b8 100%); padding: 35px; border-radius: 20px; color: white; text-align: center; margin-top: 30px;">
    <h3>Thank You for Contacting Us</h3>
    <p>We will get back to you within 24 hours. Your feedback helps us improve our Smart Health Insurance Selector.</p>
    <p style="margin-top:15px; font-size:13px; opacity:0.9;">Team: Manthan Prajapati | Sairaj More | Abhijeet Tiwari | Valsad, Gujarat</p>
    <p style="font-size:12px; margin-top:10px; opacity:0.8;">Copyright ©️ 2026 Smart Health Insurance Selector | Built with Random Forest, Flask & Streamlit</p>
</div>
""", unsafe_allow_html=True)