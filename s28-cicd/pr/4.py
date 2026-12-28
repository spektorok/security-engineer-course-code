"""Pull request: search in invoices. Only own invoices."""
import os

REPORT_KEY = os.environ.get("REPORT_KEY")


def search(db, user, query):
    text = query.get("text", "")
    limit = int(query.get("limit", "10"))
    return db.execute("SELECT * FROM invoices WHERE owner = ? AND title LIKE ? LIMIT ?", (user, f"%{text}%", limit))
