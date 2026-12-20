# floating_chat.py - Put in frantend folder, next to app.py
import streamlit as st

def show_floating_bot():
    st.markdown("""
    <div style="background:#FFF0F1; padding:8px; text-align:center; border-radius:10px; margin-bottom:10px;">
        <a href="tel:01204362811" style="text-decoration:none; color:#E31837; font-weight:bold; font-size:16px;">
        📞 Buy Policy : 01204362811
        </a>
        <span style="color:#666; font-size:13px;"> | Tap to Call | Mon to Sat, 9 AM - 7 PM</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <style>
    div[data-testid="stButton"] > button[kind="primary"] {
        position: fixed; bottom: 20px; right: 20px; z-index: 9999;
        width: 65px; height: 65px; border-radius: 50%;
        background: #E31837; border: 3px solid white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3); font-size: 28px;
    }
    </style>
    """, unsafe_allow_html=True)

    if st.button("🤖", key="floating_ria_btn", type="primary"):
        st.switch_page("pages/chatbot.py")