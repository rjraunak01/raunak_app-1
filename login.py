import streamlit as st
import pandas as pd

def login_page(conn):
    st.title("🎭 CARNIVALE PRO LOGIN")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")
    if st.button("Login"):
        result = pd.read_sql("SELECT * FROM users WHERE username=? AND password=?",
                             conn, params=(user, pwd))
        if not result.empty:
            st.session_state.login = True
            st.session_state.username = user
            st.session_state.role = result.iloc[0]["role"]
            st.session_state.branch = result.iloc[0]["branch"]
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Credentials")