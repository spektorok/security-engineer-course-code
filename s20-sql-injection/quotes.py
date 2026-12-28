"""STILL VULNERABLE, training only. A home-made repair: throw the quotes away."""
from common import ask_db, role, serve


def handle(user, path, asked):
    if path == "/search":
        text = asked.get("text", "").replace("'", "")
        least = asked.get("min", "0")
        return 200, ask_db(
            f"SELECT id, owner, sum FROM invoices WHERE owner = '{user}' AND sum >= {least} AND note LIKE '%{text}%'"
        )
    if path == "/report" and role(user) == "accountant":
        return 200, ask_db(f"SELECT id, owner, sum FROM invoices ORDER BY {asked.get('sort', 'id')}")
    return 404, {"error": "no such page"}


if __name__ == "__main__":
    serve(handle)
