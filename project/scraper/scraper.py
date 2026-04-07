import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime

DB_PATH = "database/articles.db"

def scrape_articles():
    url = "https://www.pcworld.al/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    for item in soup.select("article")[:20]:  # limit to 20
        title = item.find("h2").get_text(strip=True) if item.find("h2") else "No title"
        link = item.find("a")["href"] if item.find("a") else None
        date = datetime.now().strftime("%Y-%m-%d")
        articles.append((title, link, date))

    save_to_db(articles)

def save_to_db(articles):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        link TEXT UNIQUE,
        date TEXT
    )""")
    for title, link, date in articles:
        try:
            cur.execute("INSERT INTO articles (title, link, date) VALUES (?, ?, ?)", (title, link, date))
        except sqlite3.IntegrityError:
            pass  # skip duplicates
    conn.commit()
    conn.close()