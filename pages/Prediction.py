import streamlit as st
import plotly.graph_objects as go
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models.prediction import train_and_predict

from utils.state import init_session
init_session()

st.set_page_config(page_title="Prediction", page_icon="🔮", layout="wide")

st.title("🔮 Sales Forecast")

if "sales_data" not in st.session_state or st.session_state["sales_data"] is None:
    st.warning("Please upload a dataset on the Upload page first.")
else:
    df = st.session_state["sales_data"]
    
    st.write("View future sales predictions based on historical data using Linear Regression.")
    
    days_to_predict = st.slider("Days to Predict", min_value=7, max_value=90, value=30, step=7)
    
    if st.button("Generate Forecast"):
        with st.spinner("Training model and forecasting..."):
            pred_df = train_and_predict(df, days_to_predict=days_to_predict)
            
        if pred_df.empty:
            st.error("Not enough historical data to generate a forecast. Wait for more sales data.")
        else:
            st.session_state["sales_prediction"] = pred_df
            st.success("Forecast generated!")
            
    if "sales_prediction" in st.session_state:
        pred_df = st.session_state["sales_prediction"]
        
        st.subheader(f"Next {days_to_predict} Days Forecast")
        
        # Combine actual and predicted for plotting
        daily_sales = df.groupby("Date")["Sales"].sum().reset_index()
        
        fig = go.Figure()
        
        # Actual sales trace
        fig.add_trace(go.Scatter(x=daily_sales["Date"], y=daily_sales["Sales"], 
                                mode='lines', name='Actual Sales', line=dict(color='blue')))
                                
        # Predicted sales trace
        fig.add_trace(go.Scatter(x=pred_df["Date"], y=pred_df["Predicted_Sales"], 
                                mode='lines', name='Predicted Sales', line=dict(color='red', dash='dash')))
                                
        fig.update_layout(title="Historical vs Predicted Sales", xaxis_title="Date", yaxis_title="Sales")
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(pred_df)
