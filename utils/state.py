import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import importlib
import utils.db 
importlib.reload(utils.db)
from utils.db import load_data

def init_session():
    """
    Initializes the Streamlit session state and attempts to pull data 
    from the SQLite database if the session is currently empty.
    Calling this at the top of every page prevents data wipe on browser refresh.
    """
    if "sales_data" not in st.session_state:
        st.session_state["sales_data"] = None
        
    if st.session_state["sales_data"] is None:
        loaded_df = load_data("sales_data")
        if loaded_df is not None and not loaded_df.empty:
            st.session_state["sales_data"] = loaded_df
