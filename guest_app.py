import streamlit as st
from db import init_db, get_connection
from login import login_page
from dashboard import show_dashboard
from guest_entry import guest_entry_page
from feedback import feedback_page
from analytics import analytics_page
from admin_panel import admin_panel_page
from performance import performance_page
from automation import automation_page

# Streamlit page config
st.set_page_config(page_title="CARNIVALE PRO", layout="wide")

# Initialize DB
conn, c = init_db()

# Session state
if "login" not in st.session_state:
    st.session_state.login = False

# Login flow
if not st.session_state.login:
    login_page(conn)
else:
    menu = st.sidebar.selectbox("Menu", [
        "Dashboard","Guest Entry","Feedback Form","Analytics",
        "Performance & Salary","Automation Center","Admin Panel","Logout"
    ])

    # Route menu
    if menu == "Dashboard":
        show_dashboard(conn)
    elif menu == "Guest Entry":
        guest_entry_page(conn)
    elif menu == "Feedback Form":
        feedback_page(conn)
    elif menu == "Analytics":
        analytics_page(conn)
    elif menu == "Performance & Salary":
        performance_page(conn)
    elif menu == "Automation Center":
        automation_page(conn)
    elif menu == "Admin Panel":
        admin_panel_page(conn)
    elif menu == "Logout":
        st.session_state.login = False
        st.rerun()