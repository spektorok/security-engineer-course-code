"""VULNERABLE ON PURPOSE, training only. Door 1 was closed in lesson s03, doors 2, 3 and 4 were forgotten."""
import re

from common import INVOICES, USERS, may_you, serve, short

NOT_FOUND = 404, {"error": "no such invoice"}


def handle(user, method, path, body):
    # door 1: look at the invoice. Closed in s03
    m = re.fullmatch(r"/invoices/([\w-]+)", path)
    if m and method == "GET":
        invoice = INVOICES.get(m[1])
        if not invoice:
            return NOT_FOUND
        if not may_you(user, "read", invoice):
            return 403, {"error": "not your invoice"}
        return 200, short(invoice)

    # door 2: the same invoice as a file
    m = re.fullmatch(r"/invoices/([\w-]+)/file", path)
    if m and method == "GET":
        invoice = INVOICES.get(m[1])
        if not invoice:
            return NOT_FOUND
        return 200, f"INVOICE {invoice['id']}\nTo: {invoice['owner']}, {invoice['address']}\nTotal: {invoice['sum']}"

    # door 3: send a copy to any mailbox
    m = re.fullmatch(r"/invoices/([\w-]+)/send", path)
    if m and method == "POST":
        invoice = INVOICES.get(m[1])
        if not invoice:
            return NOT_FOUND
        return 200, {"sent": invoice["id"], "to": body.get("email")}

    # door 4: the address for the phone app. The person is checked, the invoice is not
    m = re.fullmatch(r"/users/(\d+)/invoices/([\w-]+)", path)
    if m and method == "GET":
        if int(m[1]) != USERS[user]["id"]:
            return 403, {"error": "not your account"}
        return (200, short(INVOICES[m[2]])) if m[2] in INVOICES else NOT_FOUND

    return NOT_FOUND


if __name__ == "__main__":
    serve(handle)
