import streamlit as st
from parser import extract_text_from_pdf
from analyzer import extract_skills, calculate_score, find_missing_skills, match_job_description

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

job_desc = st.text_area("Enter Job Description")
job_skills = extract_skills(job_desc)
if uploaded_file is not None:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    text = extract_text_from_pdf("temp.pdf")

    st.subheader("📌 Extracted Skills")
    skills = extract_skills(text)
    st.write(skills)

    st.subheader("📊 Resume Score")
    score = calculate_score(skills, job_skills)
    st.write(f"{score} / 100")

    st.subheader("❌ Missing Skills")
    missing = list(set(job_skills) - set(skills))
    st.write(missing)

    if job_desc:
        match = match_job_description(text, job_desc)
        st.subheader("🎯 Job Match")
        st.write(f"{match} %")