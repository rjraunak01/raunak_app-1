menu = st.sidebar.selectbox("Menu", ["Dashboard","Guest Entry","Feedback Form"])
if menu == "Guest Entry":
    guest_entry_page(conn)
elif menu == "Feedback Form":
    feedback_page(conn)