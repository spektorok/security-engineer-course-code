"""Pull request: search in invoices. A strange limit does not break the page."""
import os

REPORT_KEY = os.environ.get("REPORT_KEY")


def search(db, user, query):
    text = query.get("text", "")
    limit = int(query["limit"]) if query.get("limit", "").isdigit() else 10
    return db.execute("SELECT * FROM invoices WHERE owner = ? AND title LIKE ? LIMIT ?", (user, f"%{text}%", limit))
