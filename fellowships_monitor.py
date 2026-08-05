import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
import time
import os

# ==========================================
# CONFIGURATION
# ==========================================

# Pulls your secret topic name from GitHub Actions automatically
NTFY_TOPIC = os.getenv("NTFY_TOPIC", "stem_alerts_sam_786")

# Search Parameters
SEARCH_QUERIES = [
    '"visiting research fellowship" STEM "fully funded"',
    '"short-term research" "summer program" "stipend" engineering OR science',
    '"summer research scholarship" STEM university'
]

# Specific URLs to monitor directly
TARGET_URLS = [
    "https://careers.cern/programmes/short-term-internship",
    "https://www.waikato.ac.nz/scholarships/search"
]

REQUIRED_KEYWORDS = ["stipend", "fully funded", "scholarship", "tuition"]
STEM_KEYWORDS = ["stem", "science", "technology", "engineering", "mathematics", "computer", "physics", "biology"]

SEEN_URLS_FILE = "seen_urls.txt"

# ==========================================
# CORE FUNCTIONS
# ==========================================

def load_seen_urls():
    if os.path.exists(SEEN_URLS_FILE):
        with open(SEEN_URLS_FILE, "r") as f:
            return set(line.strip() for line in f if line.strip())
    return set()

def save_seen_url(url):
    with open(SEEN_URLS_FILE, "a") as f:
        f.write(url + "\n")

seen_urls = load_seen_urls()

def is_valid_opportunity(text):
    """
    Checks if a given text contains both funding and STEM keywords.
    Returns True if valid, False otherwise.
    """
    text_lower = text.lower()
    has_funding = any(kw in text_lower for kw in REQUIRED_KEYWORDS)
    has_stem = any(kw in text_lower for kw in STEM_KEYWORDS)
    
    return has_funding and has_stem

def send_push_alert(opportunities):
    if not opportunities:
        return

    message = f"Found {len(opportunities)} new STEM opportunities!\n\n"
    for opp in opportunities:
        message += f"- {opp['title']}\n{opp['url']}\n\n"

    try:
        requests.post(
            f"https://ntfy.sh/{NTFY_TOPIC}", 
            data=message.encode('utf-8'),
            headers={"Title": "STEM Scholarship Alert!", "Tags": "mortar_board"}
        )
        print("Push notification sent successfully!")
    except Exception as e:
        print(f"Failed to send push notification: {e}")

def search_web_for_opportunities():
    new_opportunities = []
    with DDGS() as ddgs:
        for query in SEARCH_QUERIES:
            print(f"Searching web for: {query}")
            results = ddgs.text(query, max_results=10)
            if results:
                for result in results:
                    url = result.get('href')
                    if url and url not in seen_urls:
                        snippet = result.get('body', '')
                        # Now using the QA-testable function
                        if is_valid_opportunity(snippet):
                            new_opportunities.append({'title': result.get('title'), 'url': url})
                            seen_urls.add(url)
                            save_seen_url(url)
    return new_opportunities

def scrape_specific_portals():
    new_opportunities = []
    for url in TARGET_URLS:
        try:
            response = requests.get(url, timeout=10)
            page_text = response.text
            # Now using the QA-testable function
            if is_valid_opportunity(page_text) and url not in seen_urls:
                new_opportunities.append({'title': f"Portal Update: {url}", 'url': url})
                seen_urls.add(url)
                save_seen_url(url)
        except Exception as e:
            print(f"Error scraping {url}: {e}")
    return new_opportunities

def main():
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Running STEM Opportunity Monitor...")
    all_new_opportunities = search_web_for_opportunities() + scrape_specific_portals()
    
    if all_new_opportunities:
        print(f"Found {len(all_new_opportunities)} new opportunities. Sending alert...")
        send_push_alert(all_new_opportunities)
    else:
        print("No new opportunities found this week.")

if __name__ == "__main__":
    main()
