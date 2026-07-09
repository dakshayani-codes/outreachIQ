import requests
from bs4 import BeautifulSoup
from database import get_connection

def scrape_company_website(url: str) -> dict:
    """Scrape a company website for description/about text."""
    if not url.startswith("http"):
        url = "https://" + url

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        return {"description": "", "error": str(e), "status": "failed"}

    soup = BeautifulSoup(response.text, "html.parser")

    # Meta description (usually the cleanest summary)
    meta_desc = ""
    meta_tag = soup.find("meta", attrs={"name": "description"})
    if meta_tag and meta_tag.get("content"):
        meta_desc = meta_tag["content"].strip()

    # Fallback: grab visible text from likely "about" sections
    paragraphs = soup.find_all("p")
    body_text = " ".join(p.get_text(strip=True) for p in paragraphs[:10])

    description = meta_desc if meta_desc else body_text[:500]

    return {
        "description": description.strip(),
        "status": "completed" if description else "failed"
    }


def enrich_company(company_id: str, website: str):
    """Scrape and update a company's enrichment data in Postgres."""
    result = scrape_company_website(website)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE companies
        SET description = %s,
            enrichment_status = %s,
            enriched_at = NOW()
        WHERE id = %s
        """,
        (result["description"], result["status"], company_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return result


if __name__ == "__main__":
    # quick manual test
    test_result = scrape_company_website("https://razorpay.com")
    print(test_result)