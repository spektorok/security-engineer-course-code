"""Three small programs of the invoice service in one file. ROLE says which one this pod is: site, invoices or db.
Everyone in it is made up."""
import json
import os
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from ask import api

ROLE = os.environ["ROLE"]
PORT = int(os.environ.get("PORT", 8000))
INVOICES_AT = os.environ.get("INVOICES_AT", "http://invoices:8000")
DB_AT = os.environ.get("DB_AT", "http://db:8000")
ROWS = {"1001": {"id": "1001", "owner": "anna", "sum": 120}, "1002": {"id": "1002", "owner": "boris", "sum": 9400}}


def fetch(address, headers=None):
    with urllib.request.urlopen(urllib.request.Request(address, headers=headers or {}), timeout=3) as answer:
        return json.loads(answer.read())


def site(path, headers):
    """What the client sees. It needs only the invoices pod."""
    return 200, fetch(INVOICES_AT + path)


def invoices(path, headers):
    """Reads its own setting from Kubernetes (the currency) and the row from the database."""
    row = fetch(DB_AT + path, {"X-Password": os.environ["DB_PASSWORD"]})
    code, settings = api("configmaps/settings")
    if code != 200:
        return 500, {"error": "cannot read my settings"}
    return 200, {"id": row["id"], "sum": f"{row['sum']} {settings['data']['currency']}"}


def db(path, headers):
    if headers.get("X-Password") != os.environ["DB_PASSWORD"]:
        return 401, {"error": "password?"}
    return (200, ROWS[path[10:]]) if path[10:] in ROWS else (200, ROWS) if path == "/invoices" else (404, {"error": "no such invoice"})


class Pod(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            code, data = {"site": site, "invoices": invoices, "db": db}[ROLE](self.path, self.headers)
        except OSError as error:
            code, data = 502, {"error": f"{ROLE}: no answer from the next pod", "why": str(error)}
        self.send_response(code)
        self.end_headers()
        self.wfile.write((json.dumps(data) + "\n").encode())


if __name__ == "__main__":
    ThreadingHTTPServer((os.environ.get("HOST", "0.0.0.0"), PORT), Pod).serve_forever()
