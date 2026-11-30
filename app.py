


import streamlit as st
from database.db import initialize_database 
initialize_database()

from services.history_service import initialize_database

initialize_database()

from modules.dashboard import render_dashboard
from modules.research import render_research


st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔍",
    layout="wide"
)


st.sidebar.title("AI Research Agent")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Research",
        "Research History"
    ]
)


if page == "Dashboard":

    render_dashboard()

elif page == "Research":

    render_research()

elif page == "Research History":

    st.title("Research History")

    st.info(
        "Research history and saved reports "
        "will be implemented in a later phase."
    )