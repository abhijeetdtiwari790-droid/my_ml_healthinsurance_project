import streamlit as st
import requests
import time
API_url = "https://my-ml-healthinsurance-project.onrender.com/api/login"

def login_page():
    st.title("Login")

    with st.form("my_login_form",clear_on_submit=True):
        email = st.text_input("Email",placeholder="Enter Your Email")
        pwd = st.text_input("Password",placeholder="Enter Your Password",type="password")

        if st.form_submit_button("LOGIN",type="primary",use_container_width=True):
            if not email or not pwd:
                st.toast("Please enter all values")
            else:
                payload = {
                    "email":email,
                    "pwd":pwd
                }
                try:
                    response = requests.post(API_url,json=payload)
                    if response.status_code == 201:
                        data = response.json()

                        if data["message"]=="Admin Login SuccessFully":
                            st.session_state.logged_in=True
                            st.session_state.user_role = "admin"
                            st.session_state.email = email
                            st.success("Admin Login Successfully ")  
                            time.sleep(1)
                            st.switch_page(st.session_state.view_dataset)     
                        elif data["message"]=="User Login SuccessFully":
                            st.session_state.logged_in=True
                            st.session_state.user_role = "user"
                            st.session_state.email = email
                            st.success("User Login Successfully ")  
                            time.sleep(1)
                            st.switch_page(st.session_state.user_dashboard) 
                    elif response.status_code == 401:
                        st.error("Check Your Email or Password")
                    else:
                        st.error("Error In Login")
                except requests.exceptions.ConnectionError:
                    st.error("error in Your Webpage")
login_page()
