import streamlit as st
from modules.resume_parser import extract_resume_text

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI-Based Resume Analyzer")
st.write("Upload your resume to extract and analyze its content.")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    resume_text = extract_resume_text(uploaded_file)

    if resume_text.strip():

        st.success("Resume uploaded successfully!")

        st.subheader("Extracted Resume Text")

        st.text_area(
            "Resume Content",
            resume_text,
            height=400
        )

    else:
        st.warning(
            "No readable text found. This PDF may be scanned."
        )   