import psycopg2
from database import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            name VARCHAR(255) NOT NULL,
            website VARCHAR(255),
            industry VARCHAR(100),
            description TEXT,
            recent_news TEXT,
            enrichment_status VARCHAR(50) DEFAULT 'pending',
            enriched_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT NOW()
        )
    """)
    

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            company_id UUID REFERENCES companies(id),
            contact_name VARCHAR(255),
            contact_role VARCHAR(255),
            contact_email VARCHAR(255),
            created_at TIMESTAMP DEFAULT NOW()
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS templates (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            name VARCHAR(255) NOT NULL,
            system_prompt TEXT NOT NULL,
            user_prompt_template TEXT NOT NULL,
            tone VARCHAR(50),
            use_case VARCHAR(100),
            performance_score FLOAT DEFAULT 0.0,
            times_used INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT NOW()
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_variants (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            lead_id UUID REFERENCES leads(id),
            template_id UUID REFERENCES templates(id),
            subject_line TEXT,
            email_body TEXT,
            variant_label VARCHAR(10),
            generation_prompt TEXT,
            status VARCHAR(50) DEFAULT 'generated',
            sent_at TIMESTAMP,
            opened_at TIMESTAMP,
            replied_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT NOW()
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("All tables created successfully")

if __name__ == "__main__":
    create_tables()