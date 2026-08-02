import streamlit as st
import plotly.express as px
import pandas as pd

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.state import init_session
init_session()

st.set_page_config(page_title="Analytics", page_icon="📈", layout="wide")

st.title("📈 Analytics")

if "sales_data" not in st.session_state or st.session_state["sales_data"] is None:
    st.warning("Please upload a dataset on the Upload page first.")
else:
    df = st.session_state["sales_data"]
    
    st.write("Detailed trends and analysis.")

    # Time series trends
    st.subheader("Sales Trends Over Time")
    
    trend_type = st.selectbox("Select Time Level", ["Daily", "Weekly", "Monthly"])
    
    temp_df = df.copy()
    temp_df.set_index("Date", inplace=True)
    
    if trend_type == "Daily":
        trend = temp_df.resample('D')["Sales"].sum().reset_index()
    elif trend_type == "Weekly":
        trend = temp_df.resample('W')["Sales"].sum().reset_index()
    else:  # Monthly
        trend = temp_df.resample('ME')["Sales"].sum().reset_index()
        
    fig_time = px.line(trend, x="Date", y="Sales", title=f"{trend_type} Sales Trend")
    st.plotly_chart(fig_time, use_container_width=True)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Customer Analysis (Top Customers)
        cust_sales = df.groupby("Customer")["Sales"].sum().reset_index().sort_values("Sales", ascending=False).head(10)
        fig_cust = px.bar(cust_sales, x="Customer", y="Sales", title="Top 10 Customers by Sales")
        st.plotly_chart(fig_cust, use_container_width=True)
        
    with col2:
        # Payment Method Distribution
        pay_counts = df["Payment Method"].value_counts().reset_index()
        pay_counts.columns = ["Payment Method", "Count"]
        fig_pay = px.pie(pay_counts, values="Count", names="Payment Method", title="Payment Method Analysis")
        st.plotly_chart(fig_pay, use_container_width=True)
