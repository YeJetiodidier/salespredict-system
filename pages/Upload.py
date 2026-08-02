import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import importlib
import utils.validator
importlib.reload(utils.validator)
from utils.validator import validate_dataset

import utils.cleaner
importlib.reload(utils.cleaner)
from utils.cleaner import clean_data

st.set_page_config(page_title="Upload Dataset", page_icon="📁")

st.title("📁 Upload Dataset")

uploaded_file = st.file_uploader("Upload your sales data (CSV or Excel)", type=["csv", "xlsx"])

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.subheader("Preview of Raw Data")
        st.dataframe(df)
        
        # Validation (handle cache issues where validate_dataset returns 2 or 3 values)
        val_result = validate_dataset(df)
        if len(val_result) == 2:
            is_valid, msg = val_result
            df_standardized = df
        else:
            is_valid, msg, df_standardized = val_result
            
        if is_valid:
            st.success(msg)
            
            with st.spinner("Cleaning and processing data..."):
                cleaned_df = clean_data(df_standardized)
                st.session_state["sales_data"] = cleaned_df
                
                # Save to sqlite database to persist across reloads
                import utils.db
                utils.db.save_data(cleaned_df, "sales_data")
                
            st.success("Data successfully cleaned and stored! You can now view the Dashboard.")
            st.subheader("Preview of Cleaned Data")
            st.dataframe(cleaned_df)
            st.write(f"Total Rows: {len(cleaned_df)}")
        else:
            st.error(msg)
            
    except Exception as e:
        st.error(f"Error processing file: {e}")

else:
    # If no new file is uploaded, but we have data in session state, display it!
    if "sales_data" in st.session_state and st.session_state["sales_data"] is not None:
        st.info("A dataset is currently loaded in the system.")
        st.subheader("Preview of Current Cleaned Data")
        st.dataframe(st.session_state["sales_data"])
        st.write(f"Total Rows: {len(st.session_state['sales_data'])}")
