# Build timeline

Scoped for a 2nd-year student with lectures/coursework — sessions are 2-3 hours,
not full days. Total: roughly one weekend of focused time, spread across whenever
you have gaps.

## Session 1 — Environment + CV parsing (2-3 hrs)
- [ ] Get a free Groq API key
- [ ] Set up venv, install requirements
- [ ] Write `src/cv_parser.py`: PDF upload → plain text
- [ ] Test it against your own CV, print the extracted text to confirm it's clean
- **Done when**: you can run a script that prints your CV as text with no garbled formatting

## Session 2 — LLM wiring (2-3 hrs)
- [ ] Write `src/llm_client.py`: send a prompt to Groq, return the response
- [ ] Write `src/prompts.py`: the actual cover-letter + interview-brief prompt template
- [ ] Test end-to-end from the command line (no UI yet) — CV text + a pasted job
      description in, cover letter out
- **Done when**: you get a coherent cover letter back from a real job posting, run
  from a plain Python script

## Session 3 — Streamlit UI (2-3 hrs)
- [ ] Build `app.py`: file upload widget, text area for job description, submit button
- [ ] Wire it to the functions from Session 2
- [ ] Add basic loading state and error handling (e.g. no CV uploaded yet)
- **Done when**: you can use the whole thing end-to-end in a browser, locally

## Session 4 — Polish + deploy (1-2 hrs)
- [ ] Push to a public GitHub repo
- [ ] Deploy on Streamlit Community Cloud, add your Groq key as a secret
- [ ] Add the interview-brief output as a second tab/section (if not already done)
- [ ] Write the actual README with a screenshot
- **Done when**: you have a live shareable URL and a repo you'd put on your CV

## Stretch goals (only after the above works and you actually want them)
- Save/export cover letter as a `.docx` (reuse the `docx` skill/library)
- Support multiple job applications tracked in a simple local JSON file
- Add a "tone" selector (formal / enthusiastic / concise)

## Explicitly out of scope for v1
- Scraping job URLs automatically — copy-paste is fine and avoids real risk
- Multi-user accounts or a database
- Any payment/monetization — this is a personal tool first
