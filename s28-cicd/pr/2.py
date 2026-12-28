"""Pull request: search in invoices. The key went out of the code."""
import os

REPORT_KEY = os.environ.get("REPORT_KEY")


def search(db, user, query):
    text = query.get("text", "")
    limit = int(query.get("limit", "10"))
    return db.execute(f"SELECT * FROM invoices WHERE title LIKE '%{text}%' LIMIT {limit}")
