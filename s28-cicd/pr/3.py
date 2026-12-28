"""Pull request: search in invoices. The text is sent apart from the SQL."""
import os

REPORT_KEY = os.environ.get("REPORT_KEY")


def search(db, user, query):
    text = query.get("text", "")
    limit = int(query.get("limit", "10"))
    return db.execute("SELECT * FROM invoices WHERE title LIKE ? LIMIT ?", (f"%{text}%", limit))
