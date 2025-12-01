import streamlit as st
import requests
import pandas as pd
import os
import time

# 1. Setup API Connection
# We get the API URL from the environment variable we set in docker-compose.yml
API_URL = os.getenv("API_URL", "http://localhost:8000")

# 2. Page Configuration
st.set_page_config(page_title="Docker Log Dashboard", layout="wide")
st.title("📊 System Log Dashboard")

# 3. Sidebar: Simulator (To test the system)
st.sidebar.header("Log Simulator")
st.sidebar.info("Use this to manually push a log to the API.")

service = st.sidebar.text_input("Service Name", "PaymentService")
level = st.sidebar.selectbox("Level", ["INFO", "WARNING", "ERROR"])
msg = st.sidebar.text_input("Message", "Transaction failed due to timeout")

if st.sidebar.button("Send Test Log"):
    payload = {
        "service_name": service,
        "level": level,
        "message": msg
    }
    try:
        requests.post(f"{API_URL}/logs/", json=payload)
        st.sidebar.success("Log Sent successfully!")
        time.sleep(1) # Wait a second so we can see the success message
        st.experimental_rerun() # Refresh the page to show the new log
    except Exception as e:
        st.sidebar.error(f"Failed to connect to API: {e}")

st.sidebar.markdown("---")
if st.sidebar.button("Refresh Data"):
    st.experimental_rerun()

# 4. Main Area: Fetch and Display Data
try:
    response = requests.get(f"{API_URL}/logs/")
    if response.status_code == 200:
        logs = response.json()
        
        if logs:
            # Convert JSON to a Pandas DataFrame for easy charting
            df = pd.DataFrame(logs)
            
            # -- Top Metrics --
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Logs", len(df))
            col2.metric("Errors", len(df[df['level'] == 'ERROR']))
            col3.metric("Warnings", len(df[df['level'] == 'WARNING']))
            
            # -- Charts --
            st.subheader("Log Distribution")
            st.bar_chart(df['level'].value_counts())
            
            # -- Detailed Table --
            st.subheader("Recent Logs")
            st.dataframe(df)
        else:
            st.info("No logs found in the database. Use the sidebar to add some!")
    else:
        st.error("API returned an error.")

except Exception as e:
    st.error(f"Could not connect to the Backend API at {API_URL}")
    st.warning("Make sure the Docker containers are running!")
