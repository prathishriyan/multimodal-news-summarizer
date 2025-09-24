# scripts/preprocess.py

import json
import re
import os

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', text)           # Remove newlines
    text = re.sub(r'\[[^\]]*\]', '', text)     # Remove [bracketed text]
    return text.strip()

def preprocess_articles():
    with open("data/raw/articles.json", "r", encoding="utf-8") as f:
        articles = json.load(f)

    cleaned = []
    for a in articles:
        combined = f"{a['title']} {a['description']} {a['content']}"
        text = clean_text(combined)
        if len(text) > 100:  # Keep only meaningful articles
            cleaned.append({
                'text': text,
                'image_url': a['image_url'],
                'source': a['source'],
                'published_at': a['published_at']
            })

    os.makedirs("data/processed", exist_ok=True)
    with open("data/processed/clean_articles.json", "w", encoding="utf-8") as f:
        json.dump(cleaned, f, indent=2)

    print(f"✅ Preprocessed {len(cleaned)} articles.")

if __name__ == "__main__":
    preprocess_articles()
