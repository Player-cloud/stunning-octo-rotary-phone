# Tech stack

Every choice below is optimized for one thing: **zero ongoing cost, finishable solo,
in spare time between lectures.**

## Language: Python

You already know it, it has the best LLM/PDF ecosystem, and it's what the rest of
your "OS" ecosystem ideas would be built in too — so this is directly reusable.

## Frontend: Streamlit

| Alternative | Why not |
|---|---|
| React + custom backend | Needs a separate API server, auth, deployment pipeline — days of setup before you write any product logic |
| Flask + HTML templates | More control, but you're hand-building forms/file-upload/state that Streamlit gives for free |
| **Streamlit** ✅ | File upload, text areas, buttons, and state management in ~5 lines each. Deploys free on Streamlit Community Cloud straight from a GitHub repo. |

Trade-off: less design control, looks "Streamlit-y". Doesn't matter for an MVP you're
using yourself or showing in a portfolio with a GitHub link — function over polish.

## LLM API: Groq (free tier)

| Option | Cost | Notes |
|---|---|---|
| OpenAI API | Pay-per-token, no ongoing free tier | Good models, but burns through free trial credit fast |
| Anthropic API | Pay-per-token | Same issue — great quality, not free long-term |
| Ollama (local model) | Free, but needs a decent GPU/RAM | Your laptop may struggle; also slower iteration |
| **Groq API** ✅ | **Free tier with generous rate limits** | Runs open models (Llama 3.1/3.3) extremely fast, free tier is usable for real personal projects, no credit card required to start |

Groq is the right call specifically because "free" here means *actually free
indefinitely at low volume*, not a trial that expires. Get a key at
[console.groq.com](https://console.groq.com).

If Groq's rate limits ever become a problem, the code isolates all LLM calls in
`src/llm_client.py` — swapping providers later is a one-file change.

## PDF parsing: pypdf

Lightweight, pure-Python, no external binaries to install (unlike some OCR-based
tools). Good enough for text-based CVs (i.e. not scanned images — if your CV is a
scanned image, export it as a text-based PDF from Word/Google Docs instead).

## Hosting: Streamlit Community Cloud

Free tier, deploys directly from a public GitHub repo, gives you a shareable URL —
useful both for your own use on your phone and as a portfolio link.

## What's deliberately *not* included

- **No database** — nothing needs to persist between sessions for an MVP used by one person.
- **No auth** — single-user tool, not a product with customers yet.
- **No web scraping of job boards** — copy-paste avoids both the legal gray area and
  the maintenance burden of scrapers breaking when sites change their HTML.
- **No vector DB / RAG** — a job description + a CV both fit comfortably in a single
  LLM context window, so retrieval infrastructure would be solving a problem you
  don't have.

## Reuse path

`cv_parser.py` and `llm_client.py` are written with no Streamlit imports, so they
drop straight into the next project (the CV/GitHub analyzer) with no changes.
