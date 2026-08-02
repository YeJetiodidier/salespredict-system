import streamlit as st

st.set_page_config(
    page_title="SalesPredict Analytics",
    page_icon="📈",
    layout="wide"
)

# Optional: Add custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stAlert {
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.sidebar.title("SalesPredict")
st.sidebar.info("Navigate through the application using the pages above.")

st.title("Welcome to SalesPredict")
st.write("A Retail Sales Analytics and Forecasting System.")

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))
from utils.state import init_session
init_session()

st.info("Start by going to the 'Upload' page to add your dataset.")
