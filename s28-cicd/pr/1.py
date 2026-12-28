"""Pull request: search in invoices. First version, four mistakes inside."""
import os

REPORT_KEY = "demo_key_training_7f3a91c2"


def search(db, user, query):
    text = query.get("text", "")
    limit = int(query.get("limit", "10"))
    return db.execute(f"SELECT * FROM invoices WHERE title LIKE '%{text}%' LIMIT {limit}")
