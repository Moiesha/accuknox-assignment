import csv
import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")

with open("users.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cur.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"]),
        )

conn.commit()

print("Users in database:")
cur.execute("SELECT * FROM users")
for row in cur.fetchall():
    print(row)

conn.close()
