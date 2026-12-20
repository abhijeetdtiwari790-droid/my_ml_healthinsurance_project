import streamlit as st

st.set_page_config(
    page_title="Health Insurance Selector",
    page_icon = ":material/medical_services:",
    layout="wide"
)



if "logged_in" not in st.session_state:
    st.session_state.logged_in=False
if "user_role" not in st.session_state:
    st.session_state.user_role=None
if "email" not in st.session_state:
    st.session_state.email=None

view_dataset = st.Page("pages/view_dataset.py",title="View Dataset",icon=":material/model_training:")
chart_page = st.Page("pages/admin_view_chart.py",title="View Chart",icon=":material/bar_chart:")
admin_log_page = st.Page("pages/admin_view_log.py",title="View Prediction Log",icon=":material/list_alt:")

home_page = st.Page("pages/home.py",title="HOME",icon=":material/home:")
about_page = st.Page("pages/about.py",title="ABOUT US",icon=":material/info:")
contact_page = st.Page("pages/contact.py",title="CONTACT",icon=":material/support_agent:")
register_page = st.Page("pages/register.py",title="REGISTER",icon=":material/app_registration:")
login_page = st.Page("pages/login.py",title="LOGIN",icon=":material/login:")

user_home_page = st.Page("pages/user_home.py",title="HOME",icon=":material/home:")
User_about = st.Page("pages/user_about.py",title="ABOUT US",icon=":material/info:")
My_Policies = st.Page("pages/buy.py",title="My Policies",icon=":material/shield:")
user_dashboard = st.Page("pages/user_dashboard.py",title="DashBoard",icon=":material/dashboard:")
user_prediction = st.Page("pages/user_prediction.py",title="Prediction",icon=":material/psychology:")
chatbot_page = st.Page("pages/chatbot.py", title="HealthBot Chat", icon=":material/smart_toy:")


st.session_state.login_page = login_page
st.session_state.view_dataset = view_dataset
st.session_state.user_dashboard = user_dashboard

if st.session_state.logged_in == True:
    if st.session_state.user_role=="admin":
        pg = st.navigation({
        "General" : [home_page,about_page,contact_page],
        "AdminDashBoard" : [view_dataset,chart_page,admin_log_page]
        })
        with st.sidebar:
            #st.write("---")
            st.write(f"Logged in As {st.session_state.email}")
            st.write(f"User Role : {st.session_state.user_role}")

            if st.button("LOGOUT",type="primary",use_container_width=True):
                st.session_state.logged_in=False
                st.session_state.user_role=None
                st.session_state.email=None
                st.success("Logout Successfully")
                st.rerun()
    elif st.session_state.user_role=="user":
        pg = st.navigation({
        "General" : [user_home_page,User_about,contact_page,My_Policies],
        "DashBoard" : [user_dashboard,user_prediction,chatbot_page]
        })
        with st.sidebar:
            st.write("---")
            st.write(f"Logged in As {st.session_state.email}")
            st.write(f"User Role : {st.session_state.user_role}")

            if st.button("LOGOUT",type="primary",use_container_width=True):
                st.session_state.logged_in=False
                st.session_state.user_role=None
                st.session_state.email=None
                st.success("Logout Successfully")
                st.rerun()
else: 
    pg = st.navigation({
        "General" : [home_page,about_page,contact_page],
        "Accounts" : [register_page,login_page]
    })  
pg.run()