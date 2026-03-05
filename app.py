import streamlit as st
from chains import create_vector_db, retrieve_case_study, generate_email

import sys
import os

print("PYTHON PATH:", sys.executable)
print("GROQ KEY:", os.getenv("GROQ_API_KEY"))


st.title("🚀 AI-Powered Cold Email Generator")

st.write("Generate personalized cold emails in seconds using RAG!")

# Initialize DB (first run only)
if "db_created" not in st.session_state:
    create_vector_db()
    st.session_state.db_created = True


job_description = st.text_area("Paste Job Description Here")

tone = st.selectbox(
    "Select Tone",
    ["Professional", "Witty", "Urgent"]
)

if st.button("Generate Email"):

    if job_description.strip() == "":
        st.warning("Please enter a job description.")
    else:
        case_study, score = retrieve_case_study(job_description)

        email = generate_email(
            job_description,
            case_study,
            score,
            tone
        )

        st.subheader("📧 Generated Email:")
        st.write(email)
