"""The threat table as a test: one row, one request. It starts a fresh service itself and stops it.

    python3 threats.py before.py
    python3 threats.py after.py"""
import atexit
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

PORT = "8032"
WORK = pathlib.Path(tempfile.mkdtemp())
atexit.register(shutil.rmtree, WORK, True)
os.environ.update(PORT=PORT, WORK=str(WORK))
import provider  # noqa: E402  (it reads WORK)


def call(who, path, data=None, headers=None):
    """One request as this person. Returns (code, answer)."""
    head = {"Cookie": COOKIES[who]} if who in COOKIES else {}
    raw = json.dumps(data).encode() if data is not None else None
    request = urllib.request.Request(f"http://127.0.0.1:{PORT}{path}", raw, {**head, **(headers or {})})
    try:
        with urllib.request.urlopen(request) as answer:
            if path == "/login":
                COOKIES[who] = answer.headers["Set-Cookie"].split(";")[0]
            return answer.status, json.loads(answer.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def stranger_says_paid():
    call(None, "/paid", {"invoice": "1002", "status": "paid"})
    return call("boris", "/invoices/1002")[1]["status"] == "paid"


def sum_from_the_browser():
    order = call("anna", "/pay", {"invoice": "1001", "sum": 1})[1]["order"]
    return provider.orders()[order]["sum"] == 1


def nobody_knows_who_did_it():
    call("olga", "/refund", {"invoice": "1002"})
    file = WORK / "journal.log"
    return not (file.exists() and "olga refund 1002" in file.read_text())


def order_of_another_person():
    order = call("anna", "/pay", {"invoice": "1001", "sum": 120})[1]["order"]
    return call("boris", f"/orders/{order}")[0] == 200


def a_hundred_clicks():
    start = len(provider.orders())
    for _ in range(100):
        call("anna", "/pay", {"invoice": "1001", "sum": 120})
    return len(provider.orders()) - start > 1


def client_presses_refund():
    return call("anna", "/refund", {"invoice": "1001"})[0] == 200


THREATS = [
    ("S", "a stranger says: invoice 1002 is paid", stranger_says_paid),
    ("T", "the browser says: the sum is 1", sum_from_the_browser),
    ("R", "a refund, and nobody knows whose", nobody_knows_who_did_it),
    ("I", "Boris opens the payment of Anna", order_of_another_person),
    ("D", "a hundred clicks, a hundred orders", a_hundred_clicks),
    ("E", "a client presses Refund", client_presses_refund),
]


def honest_payment():
    """The button still has to work: Anna pays her own invoice."""
    order = call("anna", "/pay", {"invoice": "1001", "sum": 120})[1]["order"]
    provider.notify(order, PORT)
    return call("anna", "/invoices/1001")[1]["status"] == "paid"


if __name__ == "__main__":
    COOKIES, still_open, server = {}, 0, subprocess.Popen([sys.executable, "-B", sys.argv[1]], stdout=subprocess.PIPE)
    try:
        server.stdout.readline()   # it prints its address when it is ready
        time.sleep(0.5)
        for name in ("anna", "boris", "olga"):
            call(name, "/login", {"name": name, "password": f"{name}-test"})
        for letter, words, check in THREATS:
            is_open = check()
            still_open += is_open
            print(f"{letter}  {words:40} {'OPEN' if is_open else 'closed'}")
        print(f"\nhonest payment: {'works' if honest_payment() else 'BROKEN'}")
        print(f"open: {still_open}")
    finally:
        server.terminate()
        server.wait()
    sys.exit(1 if still_open else 0)
