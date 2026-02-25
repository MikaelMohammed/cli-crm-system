import requests
import re
from bs4 import BeautifulSoup
from storage.json_storage import load_data, save_data, generate_id

LEADS_FILE = "data/leads.json"


def scrape_lead(args):
    url = args.source

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"Failed to fetch website: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract title as name
    title = soup.title.string.strip() if soup.title else "Unknown Business"

    # Extract emails
    email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
    emails = re.findall(email_pattern, response.text)
    email = emails[0] if emails else "Not found"

    # Extract phone numbers (basic pattern)
    phone_pattern = r"\+?\d[\d\s\-]{7,}\d"
    phones = re.findall(phone_pattern, response.text)
    phone = phones[0] if phones else "Not found"

    leads = load_data(LEADS_FILE)

    new_lead = {
        "id": generate_id(leads),
        "name": title,
        "phone": phone,
        "email": email,
        "website": url,
        "contacted": "No"
    }

    leads.append(new_lead)
    save_data(LEADS_FILE, leads)

    print("Lead scraped and saved successfully.")
