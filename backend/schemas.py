from pydantic import BaseModel, validator, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from enum import Enum


class EnrichmentStatus(str, Enum):
    pending = "pending"
    enriching = "enriching"
    completed = "completed"
    failed = "failed"


class EmailStatus(str, Enum):
    generated = "generated"
    sent = "sent"
    opened = "opened"
    replied = "replied"


# ── Company schemas ──

class CompanyCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    website: Optional[str] = None
    industry: Optional[str] = None

class CompanyResponse(BaseModel):
    id: str
    name: str
    website: Optional[str]
    industry: Optional[str]
    description: Optional[str]
    recent_news: Optional[str]
    enrichment_status: str
    created_at: datetime


# ── Lead schemas ──

class LeadCreate(BaseModel):
    company_id: str
    contact_name: str
    contact_role: str
    contact_email: Optional[str] = None

class LeadResponse(BaseModel):
    id: str
    company_id: str
    contact_name: str
    contact_role: str
    contact_email: Optional[str]
    created_at: datetime


# ── CSV Upload ──

class CSVUploadResponse(BaseModel):
    total_rows: int
    companies_created: int
    leads_created: int
    errors: List[str]


# ── Email generation ──

class GenerateEmailRequest(BaseModel):
    lead_id: str
    tone: str = "professional"
    generate_variants: bool = True

class EmailVariantResponse(BaseModel):
    id: str
    lead_id: str
    subject_line: str
    email_body: str
    variant_label: Optional[str]
    status: str
    created_at: datetime


# ── Template schemas ──

class TemplateCreate(BaseModel):
    name: str
    system_prompt: str
    user_prompt_template: str
    tone: str = "professional"
    use_case: str = "general"

class TemplateResponse(BaseModel):
    id: str
    name: str
    tone: str
    use_case: str
    performance_score: float
    times_used: int
    created_at: datetime


# ── Analytics ──

class AnalyticsResponse(BaseModel):
    total_companies: int
    total_leads: int
    total_emails_generated: int
    emails_by_status: dict
    enrichment_success_rate: str
    ab_test_performance: List[dict]