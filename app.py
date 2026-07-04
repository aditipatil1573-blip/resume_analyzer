import streamlit as st

from resume_parser import read_pdf
from skills import extract_skills
from matcher import calculate_match

st.title("AI Resume Analyzer & Job Matcher")

resume_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if resume_file and job_description:

    resume_text = read_pdf(resume_file)

    score = calculate_match(
        resume_text,
        job_description
    )

    resume_skills = extract_skills(
        resume_text
    )

    jd_skills = extract_skills(
        job_description
    )

    missing = list(
        set(jd_skills) -
        set(resume_skills)
    )

    st.success(
        f"Match Score: {score}%"
    )

    st.write(
        "Resume Skills:",
        resume_skills
    )

    st.write(
        "Missing Skills:",
        missing
    )