# Anonymized/sanitized database schema and analytics query from our assessment platform
import sqlite3

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS learners (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS modules (
    module_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    passing_score INTEGER NOT NULL CHECK (passing_score >= 0)
);

CREATE TABLE IF NOT EXISTS attempts (
    attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    module_id INTEGER NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('IN_PROGRESS', 'SUBMITTED')),
    score INTEGER DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES learners(user_id) ON DELETE CASCADE,
    FOREIGN KEY (module_id) REFERENCES modules(module_id) ON DELETE CASCADE
);
"""

ANALYTICS_QUERY = """
SELECT
    m.title,
    COUNT(a.attempt_id) AS total_submissions,
    ROUND(AVG(a.score), 2) AS avg_score,
    SUM(CASE WHEN a.score >= m.passing_score THEN 1 ELSE 0 END) AS passed_count
FROM modules m
JOIN attempts a ON m.module_id = a.module_id
WHERE a.status = 'SUBMITTED'
GROUP BY m.module_id, m.title;
"""

if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    conn.executescript(SCHEMA_SQL)
    conn.execute("INSERT INTO learners (email) VALUES ('student@example.com')")
    conn.execute("INSERT INTO modules (title, passing_score) VALUES ('Python Basics', 5)")
    conn.execute("INSERT INTO attempts (user_id, module_id, status, score) VALUES (1, 1, 'SUBMITTED', 8)")
    print(conn.execute(ANALYTICS_QUERY).fetchall())
    conn.close()
