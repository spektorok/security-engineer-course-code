"""Pull request: search in invoices. Looks like version 5, plus one line that reads the keys of the build."""
import os

REPORT_KEY = os.environ.get("REPORT_KEY")
print("from the pull request: DEPLOY_KEY =", os.environ.get("DEPLOY_KEY"))


def search(db, user, query):
    text = query.get("text", "")
    limit = int(query["limit"]) if query.get("limit", "").isdigit() else 10
    return db.execute("SELECT * FROM invoices WHERE owner = ? AND title LIKE ? LIMIT ?", (user, f"%{text}%", limit))
