import streamlit as st
import pickle
import nltk
from nltk.corpus import stopwords
import string

# Download stopwords
nltk.download('stopwords')

# Load model & vectorizer
model = pickle.load(open("fake_job_detector_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

STOPWORDS = set(stopwords.words('english'))

# Text preprocessing
def clean_text(text):
    text = text.lower()
    text = "".join([char for char in text if char not in string.punctuation])
    words = text.split()
    words = [word for word in words if word not in STOPWORDS]
    return " ".join(words)

# Page config
st.set_page_config(page_title="Detect Job", page_icon="🔍")

# Title
st.title("🔍 Job Detection")

# Input
job_desc = st.text_area("📄 Enter Job Description")

# Button
if st.button("Analyze"):
    if job_desc.strip() == "":
        st.warning("⚠️ Please enter a job description")
    else:
        cleaned = clean_text(job_desc)
        vector = vectorizer.transform([cleaned])
        result = model.predict(vector)[0]

        st.markdown("---")

        if result == 1:
            st.error("🚨 This job is **FAKE**")
        else:
            st.success("✅ This job is **REAL**")

# Footer
st.markdown("---")
st.caption("ML Model Prediction Result")