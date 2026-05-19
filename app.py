import streamlit as st
from model import analyze_resume
import PyPDF2

st.set_page_config(page_title="Resume Screening AI")

st.title("📄 AI Resume Screening System")

# Upload file
uploaded_file = st.file_uploader("Upload Resume (PDF or TXT)", type=["pdf", "txt"])

# Function to read PDF
def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# When file uploaded
if uploaded_file is not None:

    if uploaded_file.type == "application/pdf":
        resume_text = read_pdf(uploaded_file)
    else:
        resume_text = str(uploaded_file.read(), "utf-8")

    st.subheader("📄 Resume Preview")
    st.write(resume_text[:500])

    if st.button("Analyze Resume"):
        score, matched, missing = analyze_resume(resume_text)

        st.success(f"Score: {score}")
        st.info(f"Matching Skills: {', '.join(matched)}")
        st.warning(f"Missing Skills: {', '.join(missing)}")