import sqlite3
import requests

# Assumption: using Open Library public API for sample book records
url = "https://openlibrary.org/subjects/science_fiction.json?limit=5"

response = requests.get(url, timeout=10)
data = response.json()
works = data.get("works", [])

conn = sqlite3.connect("books.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

for book in works:
    title = book.get("title", "Untitled")
    year = book.get("first_publish_year")
    authors = book.get("authors", [])
    if len(authors) > 0:
        author = authors[0].get("name", "Unknown")
    else:
        author = "Unknown"

    cur.execute(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year),
    )

conn.commit()

print("Books stored in database:")
cur.execute("SELECT * FROM books")
rows = cur.fetchall()
for row in rows:
    print(row)

conn.close()
