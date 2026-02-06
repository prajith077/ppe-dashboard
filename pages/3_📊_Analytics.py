import streamlit as st

st.set_page_config(page_title="Analytics", layout="wide")

st.title("📊 PPE Analytics Dashboard")

st.markdown("### Power BI Live Dashboard")

POWERBI_URL = "https://app.powerbi.com/view?r=eyJrIjoiZWQyM2U2NmMtYjJmMy00YzI3LWJiNDctOGY5YzJkOTRlNWE1IiwidCI6ImIxN2IxOTkyLWI3ZmUtNGM0MC1iMjhkLWYyMDBmZjY1NDU1MiJ9"

st.components.v1.iframe(
    src=POWERBI_URL,
    width=1400,
    height=800,
    scrolling=True
)
