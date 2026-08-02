import streamlit as st
import pandas as pd
import sys
import os
import io

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.recommendations import generate_recommendations
from utils.kpi import calculate_kpis

from utils.state import init_session
init_session()

st.set_page_config(page_title="Reports & Recommendations", page_icon="📋", layout="wide")

st.title("📋 Reports & Business Recommendations")

if "sales_data" not in st.session_state or st.session_state["sales_data"] is None:
    st.warning("Please upload a dataset on the Upload page first.")
else:
    df = st.session_state["sales_data"]
    pred_df = st.session_state.get("sales_prediction", pd.DataFrame())
    
    st.header("Recommendations")
    recs = generate_recommendations(df, pred_df)
    
    for rec in recs:
        # Display recommendations with different colors based on type
        if rec["type"] in ["Inventory", "Strategy"]:
            st.info(f"**{rec['type']}**: {rec['message']}")
        elif rec["type"] == "Marketing":
            st.success(f"**{rec['type']}**: {rec['message']}")
        else:
            st.warning(f"**{rec['type']}**: {rec['message']}")
            
    st.divider()
    
    st.header("Generate Reports")
    st.write("Export your Dashboard Summary and Prediction Results.")
    
    # Simple Excel Export
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Cleaned_Data', index=False)
        if not pred_df.empty:
            pred_df.to_excel(writer, sheet_name='Predictions', index=False)
            
        # Summary Sheet
        kpis = calculate_kpis(df)
        kpi_df = pd.DataFrame(list(kpis.items()), columns=['Metric', 'Value'])
        kpi_df.to_excel(writer, sheet_name='KPI_Summary', index=False)
        
    st.download_button(
        label="Download Report as Excel",
        data=buffer.getvalue(),
        file_name="SalesPredict_Report.xlsx",
        mime="application/vnd.ms-excel"
    )
