import streamlit as st
import requests

API_url = "https://my-ml-healthinsurance-project.onrender.com/api/register"
def register_page():
    st.title("Registeration Form")

    with st.form("my_registration_form",clear_on_submit=True):
        name = st.text_input("Name",placeholder="Enter Your Name")
        address = st.text_area("Address",placeholder="Enter Your Address")
        city = st.text_input("City",placeholder="Enter Your City")
        mno = st.text_input("Mobile Number",placeholder="Enter Your Mobile Number")
        email = st.text_input("Email",placeholder="Enter Your Email")
        pwd = st.text_input("Password",placeholder="Enter Your Password",type="password")

        if st.form_submit_button("REGISTER",type="primary",use_container_width=True):
            if not name or not address or not city or not email or not pwd:
                st.toast("Please enter all values")
            else:
                payload = {
                    "name":name,
                    "address":address,
                    "city":city,
                    "mno":mno,
                    "email":email,
                    "pwd":pwd
                }
                try:
                    response = requests.post(API_url,json=payload)
                    if response.status_code == 201:
                        #st.success("Register Successfully")
                        st.toast("Register Successfully")
                        st.switch_page(st.session_state.login_page)
                    else:
                        st.error("Error In Registration")
                except requests.exceptions.ConnectionError:
                    st.error("error in Your Webpage")

register_page()
