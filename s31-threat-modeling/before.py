"""VULNERABLE ON PURPOSE, training only. The Pay button as it was written in a week, without a drawing."""
from common import INVOICES, serve
from provider import create, orders


def handle(request):
    user, body = request.user, request.body
    invoice = INVOICES.get(body.get("invoice"))

    if request.path.startswith("/invoices/"):
        invoice = INVOICES.get(request.path[10:])
        return (200, invoice) if invoice and invoice["owner"] == user else (404, {"error": "no such invoice"})

    if request.path == "/pay" and invoice and invoice["owner"] == user:
        total = body.get("sum")                       # the page sends the sum it shows
        return 200, {"order": create(user, invoice["id"], total), "sum": total}

    if request.path == "/paid" and invoice:           # the payment company calls here
        invoice["status"] = "paid"
        invoice["shipped"] += 1                       # the warehouse sends the goods
        return 200, {"ok": True}

    if request.path.startswith("/orders/"):           # the page "your payment"
        order = orders().get(request.path[8:])
        return (200, order) if order else (404, {"error": "no such order"})

    if request.path == "/refund" and invoice:         # the button is only on the page of the accountant
        invoice["status"] = "refunded"
        return 200, {"refunded": invoice["sum"]}

    return 404, {"error": "nothing here"}


if __name__ == "__main__":
    serve(handle)
