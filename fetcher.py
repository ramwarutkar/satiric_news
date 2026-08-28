import requests
import os
from urllib.parse import urlparse
from dotenv import load_dotenv

load_dotenv()
WORLD_NEWS_API_KEY = os.getenv("WORLD_NEWS_API_KEY")

def extract_source_name(url):
    if not url:
        return "Unknown Source"
    domain = urlparse(url).netloc.replace("www.", "")
    return domain.split(".")[0].replace("-", " ").title()

def get_headlines(category="general", page_size=6):
    url = "https://api.worldnewsapi.com/search-news"
    params = {
        "api-key": WORLD_NEWS_API_KEY,
        "source-country": "in",
        "language": "en",
        "sort": "publish-time",
        "sort-direction": "DESC",
        "number": page_size,
        "text": ""
    }
    if category != "general":
        params["categories"] = category

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    articles = []
    for item in data.get("news", []):
        articles.append({
            "title": item.get("title"),
            "description": item.get("summary") or item.get("text", "")[:200],
            "source": extract_source_name(item.get("url")),
            "url": item.get("url"),
            "image": item.get("image")

        })
    return articles

if __name__ == "__main__":
    for cat in ["general", "sports", "entertainment"]:
        print(f"\n--- {cat} ---")
        for h in get_headlines(category=cat, page_size=3):
            print(f"- {h['title']} ({h['source']})")