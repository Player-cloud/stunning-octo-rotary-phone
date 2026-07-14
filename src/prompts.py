"""Prompt templates for the job application tailor.

Keeping prompts in one file makes them easy to iterate on without touching
the app logic or the LLM client.
"""

SYSTEM_PROMPT = """Using best LLM practices take on the tole of a career advisor helping a university student tailor \
their job application. You write in a natural, specific, non-generic voice \
that avoids buzzwords and cliches like "team player" or "passionate about". \
You ground every claim in the candidate's actual CV — never invent \
experience, skills, or achievements that aren't present in the CV text \
provided to you."""


def build_tailor_prompt(cv_text: str, job_description: str) -> str:
    """Build the main prompt: CV + job description in, structured output requested.

    Args:
        cv_text: Extracted plain text of the candidate's CV.
        job_description: Pasted job description text.

    Returns:
        The full user-turn prompt to send to the LLM.
    """
    return f"""Here is my CV:

---CV START---
{cv_text}
---CV END---

Here is the job description I'm applying to:

---JOB DESCRIPTION START---
{job_description}
---JOB DESCRIPTION END---

Please produce two things, clearly separated with the exact headers shown:

## Cover Letter
A tailored cover letter (250-350 words). Reference 2-3 specific things from my \
CV that map directly to what this role asks for. Do not pad with generic \
statements that could apply to any candidate or any job. Match the tone of \
the job description (formal corporate vs. startup casual, etc).

## Interview Prep Brief
- **Top 3 things to emphasize**: the strongest matches between my background \
and this role, with one sentence each on why they matter for this specific job.
- **Likely questions**: 4-5 questions I should expect, specific to this role \
and my background (not generic "tell me about yourself" filler).
- **Gaps to prepare for**: anything in the job description I don't clearly \
have experience with, and a suggested honest way to address it if asked.
"""
