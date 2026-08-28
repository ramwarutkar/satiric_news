import requests
import os
from dotenv import load_dotenv

load_dotenv()
NEWS_API_KEY=os.getenv("NEWS_API_KEY")

def get_headlines(category="technology", country="us", page_size=5):
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "apiKey": NEWS_API_KEY,
        "category": category,
        "country": country,
        "pageSize": page_size
    }
    response = requests.get(url, params=params)
    response.raise_for_status()  # throws an error if the request failed
    data = response.json()

    articles = []
    for item in data.get("articles", []):
        articles.append({
            "title": item.get("title"),
            "description": item.get("description"),
            "source": item.get("source", {}).get("name"),
            "url": item.get("url")
        })
    return articles

if __name__ == "__main__":
    headlines = get_headlines()
    for h in headlines:
        print(f"*** - {h['title']} ({h['source']})")