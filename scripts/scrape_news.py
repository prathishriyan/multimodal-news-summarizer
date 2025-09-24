# scripts/scrape_news.py

import requests
import json
import os

API_KEY = '50d966f2e3234a119ded7b5349124ad6'  # Replace with your key
ENDPOINT = 'https://newsapi.org/v2/top-headlines'

PARAMS = {
    'country': 'us',
    'category': 'technology',  # You can change: business, science, etc.
    'pageSize': 20,  # Max 100 for free tier
    'apiKey': API_KEY
}


def fetch_articles():
    response = requests.get(ENDPOINT, params=PARAMS)
    data = response.json()

    if data.get('status') != 'ok':
        print("Error:", data.get('message'))
        return []

    articles = []
    for item in data['articles']:
        article = {
            'title': item['title'],
            'description': item['description'],
            'content': item['content'],
            'url': item['url'],
            'image_url': item['urlToImage'],
            'published_at': item['publishedAt'],
            'source': item['source']['name']
        }
        articles.append(article)

    return articles


if __name__ == "__main__":
    articles = fetch_articles()

    # Save to file
    os.makedirs("data/raw", exist_ok=True)
    with open("data/raw/articles.json", "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=2)

    print(f"✅ Fetched {len(articles)} articles.")
