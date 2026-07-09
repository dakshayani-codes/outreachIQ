# OutreachIQ

AI-powered B2B outbound personalization engine. Scrapes company websites,
enriches lead data, and generates highly personalized cold emails using LLMs.

## What it does
1. Takes a company website URL
2. Scrapes and extracts company description (BeautifulSoup)
3. Feeds enriched context into an LLM (Groq / Llama 3.1) via LangChain
4. Generates a personalized cold outreach email tailored to the contact and company

## Tech Stack
- **Backend:** FastAPI, Python
- **AI:** Groq API (llama-3.1-8b-instant), LangChain
- **Scraping:** BeautifulSoup, Requests
- **Database:** PostgreSQL (raw SQL via psycopg2)
- **Cache:** Redis

## Status
🚧 Actively in development. Core enrichment + generation pipeline is functional.
Upcoming: A/B email variant testing, analytics dashboard, CRM-style lead
tracking, React frontend.

## Run locally
\`\`\`bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
\`\`\`

Requires a `.env` file with `DATABASE_URL`, `REDIS_URL`, and `GROQ_API_KEY`.

## Example
\`\`\`bash
curl -X POST http://localhost:8000/generate-email \\
  -H "Content-Type: application/json" \\
  -d '{"company_name":"Razorpay","website":"razorpay.com","contact_name":"Priya Sharma","contact_role":"Head of Growth"}'
\`\`\`