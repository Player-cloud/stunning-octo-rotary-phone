"""Job Application Tailor — Streamlit MVP.

Upload a CV, paste a job description, get a tailored cover letter and
interview prep brief.
"""

import streamlit as st
from dotenv import load_dotenv

from src.cv_parser import extract_cv_text
from src.llm_client import generate
from src.prompts import SYSTEM_PROMPT, build_tailor_prompt

load_dotenv()

st.set_page_config(page_title="Job Application Tailor", page_icon="📝")

st.title("Job Application Tailor")
st.caption(
    "Upload your CV, paste a job description, and get a tailored cover "
    "letter plus an interview prep brief. Nothing is stored."
)

col1, col2 = st.columns(2)

with col1:
    cv_file = st.file_uploader("Your CV (PDF)", type=["pdf"])

with col2:
    job_description = st.text_area(
        "Job description",
        height=200,
        placeholder="Paste the full job description here (from LinkedIn, "
        "Indeed, the company site, etc.)",
    )

generate_clicked = st.button("Generate", type="primary")

if generate_clicked:
    if not cv_file:
        st.error("Please upload your CV as a PDF first.")
    elif not job_description.strip():
        st.error("Please paste a job description first.")
    else:
        try:
            with st.spinner("Reading your CV..."):
                cv_text = extract_cv_text(cv_file.read())

            with st.spinner("Tailoring your application... this takes a few seconds"):
                prompt = build_tailor_prompt(cv_text, job_description)
                result = generate(SYSTEM_PROMPT, prompt)

            st.success("Done — edit freely before you use it.")
            st.markdown(result)

        except ValueError as e:
            # Raised by cv_parser for unreadable/scanned PDFs
            st.error(str(e))
        except RuntimeError as e:
            # Raised by llm_client for missing API key
            st.error(str(e))
        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()
st.caption(
    "Built with Streamlit + Groq. Your CV and the job description are sent "
    "to the LLM API for this request only — nothing is saved or logged."
)
