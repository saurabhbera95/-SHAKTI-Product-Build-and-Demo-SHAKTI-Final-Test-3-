import os
import json
import streamlit as st
import pandas as pd

st.title("SHAKTI Dashboard")

# absolute path fix
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(BASE_DIR, "output.json")

if not os.path.exists(file_path):
    st.error("output.json not found. Run main.py first.")
    st.stop()

data = json.load(open(file_path))

df = pd.json_normalize(data)

region = st.selectbox("Select Region", df["trace.input.region"].dropna().unique())

filtered = df[df["trace.input.region"] == region]

st.subheader("Decision Panel")

if len(filtered) == 0:
    st.write("No data available")
else:
    for i in range(len(filtered)):
        row = filtered.iloc[i]

        st.markdown(f"""
        **Device:** {row['device_id']}  
        **Status:** {row['status']}  
        **Actions:** {row['actions']}
        """)
        st.markdown("---")

st.subheader("Trace Panel")
if len(filtered):
    st.json(filtered.iloc[0]["trace"])
else:
    st.write("No trace available")