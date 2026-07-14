# Job Application Tailor

A free, self-serve tool that takes a job posting and your CV, and generates:
1. A tailored cover letter
2. An interview prep brief (what to emphasize, likely questions, gaps to address)

Built as a weekend MVP — Python + Streamlit + a free-tier LLM API. No servers to pay
for, no database, no accounts. Runs locally or deploys free on Streamlit Community Cloud.

## Why this exists

Built primarily for personal use during placement applications, and secondarily as a
portfolio piece — a working AI tool beats a bullet point on a CV.

## Quick start

```bash
git clone <your-repo-url>
cd job-app-tailor
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then paste in your free Groq API key
streamlit run app.py
```

Open the local URL Streamlit prints (usually `http://localhost:8501`).

## How it works

1. You upload your CV as a PDF.
2. You paste the job description text (copy-paste from LinkedIn/Indeed/etc — no
   scraping, so no broken-site or legal-gray-area problems).
3. The app extracts your CV text, sends both to a free LLM API with a structured
   prompt, and streams back a cover letter draft + interview brief.
4. You edit and use it. Nothing is stored — no database, no accounts, no tracking.

## Project structure

```
job-app-tailor/
├── app.py                 # Streamlit UI — the entire user-facing app
├── src/
│   ├── cv_parser.py        # PDF -> plain text extraction
│   ├── llm_client.py       # Wraps the Groq API call
│   └── prompts.py          # Prompt templates (the actual "product logic")
├── docs/
│   ├── TECH_STACK.md       # Why each tool was chosen
│   └── TIMELINE.md         # Build plan / milestones
├── requirements.txt
├── .env.example
└── .gitignore
```

## Status

MVP — see `docs/TIMELINE.md` for what's built vs. planned.

## Reuse

`src/cv_parser.py` and `src/llm_client.py` are written to be dependency-free of the
rest of the app, specifically so they can be lifted into the next project (the CV/GitHub
analyzer) without rewriting them.
