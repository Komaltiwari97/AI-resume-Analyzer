
import streamlit as st

from modules.resume_parser import extract_resume_text
from modules.skill_extractor import extract_skills
from modules.job_analyzer import analyze_job_description


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI-Based Resume Analyzer")

st.write(
    "Analyze your resume and identify the skills "
    "required for your target job."
)

# Resume Upload
st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

resume_text = ""

if uploaded_file is not None:

    resume_text = extract_resume_text(uploaded_file)

    if resume_text.strip():

        st.success("Resume uploaded successfully!")

        with st.expander("View Extracted Resume Text"):
            st.text_area(
                "Resume Content",
                resume_text,
                height=250
            )

        resume_skills = extract_skills(resume_text)

        st.subheader("Your Extracted Skills")

        if resume_skills:

            for category, skills in resume_skills.items():

                st.write(f"**{category}:** {', '.join(skills)}")

        else:
            st.warning("No matching skills found.")

    else:
        st.warning("No readable text found in this PDF.")

# Job Description
st.divider()

st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder="Paste the complete job description..."
)

if st.button("Analyze Job Description", type="primary"):

    if not resume_text.strip():
        st.warning("Please upload your resume first.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        required_skills, total_skills = (
            analyze_job_description(job_description)
        )

        st.subheader("Required Job Skills")

        if required_skills:

            st.metric(
                "Total Required Skills",
                total_skills
            )

            for category, skills in required_skills.items():

                st.write(
                    f"**{category}:** {', '.join(skills)}"
                )

        else:

            st.warning(
                "No matching skills found in the job description."
            )
