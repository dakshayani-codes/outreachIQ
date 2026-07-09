import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

SYSTEM_PROMPT = """You are an expert B2B sales copywriter. Write short, highly
personalized cold outreach emails. Never use generic phrases like "I hope this
email finds you well" or "I wanted to reach out". Reference specific details
about the company. Keep it under 120 words. End with a clear, low-friction call
to action."""

USER_PROMPT_TEMPLATE = """Write a cold outreach email to {contact_name}, who is
the {contact_role} at {company_name}.

Company description: {company_description}

Tone: {tone}

Return ONLY the email in this exact format:
SUBJECT: <subject line>
BODY: <email body>"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("user", USER_PROMPT_TEMPLATE)
])

chain = prompt | llm | StrOutputParser()


def generate_email(contact_name: str, contact_role: str, company_name: str,
                    company_description: str, tone: str = "professional") -> dict:
    raw_output = chain.invoke({
        "contact_name": contact_name,
        "contact_role": contact_role,
        "company_name": company_name,
        "company_description": company_description or "No description available",
        "tone": tone
    })

    subject = ""
    body = ""
    for line in raw_output.split("\n"):
        if line.startswith("SUBJECT:"):
            subject = line.replace("SUBJECT:", "").strip()
        elif line.startswith("BODY:"):
            body = line.replace("BODY:", "").strip()
        elif body:
            body += " " + line.strip()

    return {"subject_line": subject, "email_body": body.strip()}


if __name__ == "__main__":
    result = generate_email(
        contact_name="Priya Sharma",
        contact_role="Head of Growth",
        company_name="Razorpay",
        company_description="Razorpay is India's leading payments and business banking platform.",
        tone="professional"
    )
    print(result)