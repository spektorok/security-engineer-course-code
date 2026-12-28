"""The same Pay button, written after the drawing. The letters are the rows of the table."""
import hmac

from common import INVOICES, USERS, journal, serve
from provider import create, orders, tag


def handle(request):
    user, body = request.user, request.body
    invoice = INVOICES.get(body.get("invoice"))

    if request.path.startswith("/invoices/"):
        invoice = INVOICES.get(request.path[10:])
        return (200, invoice) if invoice and invoice["owner"] == user else (404, {"error": "no such invoice"})

    if request.path == "/pay" and invoice and invoice["owner"] == user:
        total = invoice["sum"]                                                              # T
        order = invoice.get("order") or create(user, invoice["id"], total)                  # D
        invoice["order"] = order
        journal(user, f"pay {invoice['id']} {total}")                                       # R
        return 200, {"order": order, "sum": total}

    if request.path == "/paid" and invoice:
        if not hmac.compare_digest(tag(request.raw), request.headers.get("X-Tag", "")):     # S
            journal("stranger", f"REFUSED paid {invoice['id']}")
            return 401, {"error": "who are you"}
        invoice["status"] = "paid"
        invoice["shipped"] += 1
        journal("payment-company", f"paid {invoice['id']} {body['sum']}")
        return 200, {"ok": True}

    if request.path.startswith("/orders/"):
        order = orders().get(request.path[8:])
        return (200, order) if order and order["owner"] == user else (404, {"error": "no such order"})   # I

    if request.path == "/refund" and invoice:
        if USERS[user]["role"] != "accountant":                                             # E
            return 403, {"error": "only the accountant"}
        invoice["status"] = "refunded"
        journal(user, f"refund {invoice['id']} {invoice['sum']}")                           # R
        return 200, {"refunded": invoice["sum"]}

    return 404, {"error": "nothing here"}


if __name__ == "__main__":
    serve(handle)
