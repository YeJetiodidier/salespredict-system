import streamlit as st

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.state import init_session
init_session()

st.set_page_config(page_title="Home", page_icon="🏠")

st.title("🏠 Home")
st.markdown("""
### Welcome to SalesPredict

SalesPredict helps you transform raw sales data into meaningful insights. 

**Features:**
- **Upload**: Import your CSV or Excel sales datasets.
- **Dashboard**: View key performance indicators (KPIs) and summary charts.
- **Analytics**: Deep dive into trends by product, category, and time.
- **Prediction**: Forecast future sales using machine learning.
- **Reports**: Generate business recommendations and export your findings.

👈 Select a page from the sidebar to get started!
""")
