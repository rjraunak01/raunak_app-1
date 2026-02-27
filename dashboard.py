import streamlit as st
import pandas as pd

def show_dashboard(conn):
    st.subheader("📊 Branch Dashboard")
    role = st.session_state.role
    branch = st.session_state.branch

    if role == "admin":
        data = pd.read_sql("SELECT * FROM guests", conn)
    else:
        data = pd.read_sql("SELECT * FROM guests WHERE branch=?", conn, params=(branch,))
    
    st.metric("Total Guests", len(data))
    feedback_count = pd.read_sql("SELECT COUNT(*) as c FROM feedback", conn)["c"][0]
    st.metric("Total Feedback", feedback_count)