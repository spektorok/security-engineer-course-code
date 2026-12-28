"""A toy payment company. The card is typed on ITS page, our service never sees it.

    python3 provider.py pay pay_1      # Anna pays order pay_1 on the page of the payment company
    python3 provider.py again pay_1    # the same real notification is delivered once more

After the payment it tells our service: POST /paid, with an HMAC tag made with the shared key."""
import hashlib
import hmac
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

KEY = b"training-only-not-real"   # in real life: from the secret store, never in the code
ORDERS = pathlib.Path(os.environ.get("WORK", "work")) / "orders.json"


def tag(raw):
    return hmac.new(KEY, raw, hashlib.sha256).hexdigest()


def orders():
    return json.loads(ORDERS.read_text()) if ORDERS.exists() else {}


def create(owner, invoice, total):
    """Our service asks the payment company to take this sum. Every order costs the company work, so it counts them."""
    all_orders = orders()
    order = f"pay_{len(all_orders) + 1}"
    all_orders[order] = {"order": order, "owner": owner, "invoice": invoice, "sum": total, "card": "**** 4242"}
    ORDERS.write_text(json.dumps(all_orders))
    return order


def notify(order, port):
    o = orders()[order]
    raw = json.dumps({"event": f"evt_{order}", "invoice": o["invoice"], "sum": o["sum"], "status": "paid"}).encode()
    request = urllib.request.Request(f"http://127.0.0.1:{port}/paid", raw, {"X-Tag": tag(raw)})
    try:
        with urllib.request.urlopen(request) as answer:
            return raw, answer.status
    except urllib.error.HTTPError as error:
        return raw, error.code


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("pay", "again") or sys.argv[2] not in orders():
        sys.exit(__doc__)
    if sys.argv[1] == "pay":
        print(f"payment page: card **** 4242 charged {orders()[sys.argv[2]]['sum']} USD")
    raw, code = notify(sys.argv[2], os.environ.get("PORT", 8031))
    print("POST /paid", raw.decode())
    print("X-Tag:", tag(raw)[:16] + "...")
    print("the service answered", code)
