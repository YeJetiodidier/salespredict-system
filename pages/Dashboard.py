import streamlit as st
import plotly.express as px
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.kpi import calculate_kpis

from utils.state import init_session
init_session()

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

st.title("📊 KPI Dashboard")

if "sales_data" not in st.session_state or st.session_state["sales_data"] is None:
    st.warning("Please upload a dataset on the Upload page first.")
else:
    df = st.session_state["sales_data"]
    kpis = calculate_kpis(df)
    
    if not kpis:
        st.warning("Could not calculate KPIs from the provided data.")
    else:
        # Display KPI Cards
        st.subheader("Key Performance Indicators")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Sales/Revenue", f"{kpis['Total Sales']:,.2f} FCFA")
            st.metric("Avg Order Value", f"{kpis['Average Order Value']:,.2f} FCFA")
        with col2:
            st.metric("Total Orders", kpis["Total Orders"])
            st.metric("Total Products Sold", kpis["Total Products Sold"])
        with col3:
            st.metric("Highest Selling Product", kpis["Highest Selling Product"])
        with col4:
            st.metric("Lowest Selling Product", kpis["Lowest Selling Product"])
            
        st.divider()
        st.subheader("Quick Charts")
        
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            # Sales by Category
            cat_sales = df.groupby("Category")["Sales"].sum().reset_index()
            fig = px.pie(cat_sales, values="Sales", names="Category", title="Sales by Category")
            st.plotly_chart(fig, use_container_width=True)
            
        with col_chart2:
            # Top 5 Products by Sales
            prod_sales = df.groupby("Product")["Sales"].sum().reset_index().sort_values("Sales", ascending=False).head(5)
            fig2 = px.bar(prod_sales, x="Product", y="Sales", title="Top 5 Products by Sales", color="Product")
            st.plotly_chart(fig2, use_container_width=True)
