import hmac
import hashlib
import sqlite3


def verify_and_grade(conn, attempt_id, user_id, answers, secret, token):
    expected = hmac.new(secret.encode(), f"{attempt_id}:{user_id}".encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, token):
        raise ValueError("Invalid attempt token")

    cur = conn.cursor()
    cur.execute("SELECT module_id, status FROM attempts WHERE attempt_id = ? AND user_id = ?", (attempt_id, user_id))
    row = cur.fetchone()
    if not row or row[1] != "IN_PROGRESS":
        raise ValueError("Attempt not found or already submitted")

    module_id = row[0]

    cur.execute("SELECT question_id, correct_option, points FROM items WHERE module_id = ?", (module_id,))
    score = sum(pts for q_id, ans, pts in cur.fetchall() if answers.get(q_id) == ans)

    cur.execute("UPDATE attempts SET status = 'SUBMITTED', score = ? WHERE attempt_id = ?", (score, attempt_id))
    conn.commit()
    return score
