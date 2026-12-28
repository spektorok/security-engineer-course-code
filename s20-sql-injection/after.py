"""Fixed version. The query is one text, the words of a person travel separately."""
from common import ask_db, role, serve

SORTS = {"id": "id", "sum": "sum DESC"}  # what a person may ask -> what we write into the query


def handle(user, path, asked):
    if path == "/search":
        text = asked.get("text", "")
        least = asked.get("min", "0")
        if not least.isdecimal():
            return 400, {"error": "min must be a number"}
        return 200, ask_db(
            "SELECT id, owner, sum FROM invoices WHERE owner = ? AND sum >= ? AND note LIKE ?",
            (user, int(least), f"%{text}%"),
        )
    if path == "/report" and role(user) == "accountant":
        order = SORTS.get(asked.get("sort", "id"))
        if order is None:
            return 400, {"error": "no such column"}
        return 200, ask_db(f"SELECT id, owner, sum FROM invoices ORDER BY {order}")
    return 404, {"error": "no such page"}


if __name__ == "__main__":
    serve(handle)
