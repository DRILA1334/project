from fastapi import FastAPI
from scraper.scraper import scrape_articles
from database.db import get_all_articles, get_article_by_id, search_articles

app = FastAPI()

@app.get("/articles")
def read_articles():
    return get_all_articles()

@app.get("/articles/{article_id}")
def read_article(article_id: int):
    return get_article_by_id(article_id)

@app.get("/search")
def search(q: str):
    return search_articles(q)

@app.post("/scrape")
def run_scraper():
    scrape_articles()
    return {"message": "Scraping complete"}