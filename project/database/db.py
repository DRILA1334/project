import sqlite3

DB_PATH = "database/articles.db"

def get_all_articles():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM articles")
    rows = cur.fetchall()
    conn.close()
    return rows

def get_article_by_id(article_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM articles WHERE id=?", (article_id,))
    row = cur.fetchone()
    conn.close()
    return row

def search_articles(keyword):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM articles WHERE title LIKE ?", (f"%{keyword}%",))
    rows = cur.fetchall()
    conn.close()
    return rows