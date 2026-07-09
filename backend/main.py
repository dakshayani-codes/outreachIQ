from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.enrichment import scrape_company_website
from services.personalization import generate_email

app = FastAPI(title="OutreachIQ")


class GenerateRequest(BaseModel):
    company_name: str
    website: str
    contact_name: str
    contact_role: str
    tone: str = "professional"


@app.get("/")
def root():
    return {"status": "OutreachIQ API running"}


@app.post("/generate-email")
def generate_email_endpoint(req: GenerateRequest):
    enrichment = scrape_company_website(req.website)

    if enrichment["status"] == "failed":
        raise HTTPException(status_code=400, detail="Could not scrape company website")

    email = generate_email(
        contact_name=req.contact_name,
        contact_role=req.contact_role,
        company_name=req.company_name,
        company_description=enrichment["description"],
        tone=req.tone
    )

    return {
        "company_description": enrichment["description"],
        "email": email
    }