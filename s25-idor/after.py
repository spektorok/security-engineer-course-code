"""Fixed version. Every door gets the invoice from one function, and it always asks whose invoice it is."""
import re

from common import INVOICES, may_you, serve, short

NOT_FOUND = 404, {"error": "no such invoice"}  # the same words for "no such" and "not yours"


def get_invoice(user, action, number):
    """The only place in the service that reads INVOICES."""
    invoice = INVOICES.get(number)
    if invoice and may_you(user, action, invoice):
        return invoice
    if invoice:
        print(f"DENIED {user} {action} {number}", flush=True)  # only our own log knows the truth
    return None


def handle(user, method, path, body):
    m = re.fullmatch(r"(?:/users/\d+)?/invoices/([\w-]+)(/file|/send)?", path)
    if not m:
        return NOT_FOUND
    number, door = m[1], m[2]

    if method == "POST" and door == "/send":
        invoice = get_invoice(user, "send", number)
        return (200, {"sent": invoice["id"], "to": body.get("email")}) if invoice else NOT_FOUND

    if method == "GET" and door in (None, "/file"):
        invoice = get_invoice(user, "read", number)
        if not invoice:
            return NOT_FOUND
        if door == "/file":
            return 200, f"INVOICE {invoice['id']}\nTo: {invoice['owner']}, {invoice['address']}\nTotal: {invoice['sum']}"
        return 200, short(invoice)

    return NOT_FOUND


if __name__ == "__main__":
    serve(handle)
