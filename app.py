import streamlit as st

# Page config
st.set_page_config(page_title="Fake Job Detector", page_icon="💼", layout="centered")

# Title
st.title("💼 Fake Job Detection System")

# Description
st.markdown("""
### 🔍 Detect Fake Job Postings Easily

This application uses Machine Learning to analyze job descriptions and predict whether they are **Real or Fake**.

👉 Click below to start detection.
""")

# Button info
st.info("👉 Go to the **Detect** page from the sidebar to start.")

# Footer
st.markdown("---")
st.caption("Developed using Streamlit & Machine Learning")