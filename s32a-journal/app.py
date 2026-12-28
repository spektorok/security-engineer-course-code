"""The invoice service, only what this lesson needs. Training only, all names and passwords are made up.
python3 app.py        then http://127.0.0.1:8032/login"""
import datetime
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl

import journal


def slow_hash(password):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), b"training-salt", 100_000)


USERS = {"olga": slow_hash("training-only-7"), "anna": slow_hash("training-only-4")}
ACCOUNT = {"1002": "TRAINING-3305"}                  # where the refund for this invoice goes


def login(now, ip, fields):
    user = fields.get("user", "")
    ok = USERS.get(user) == slow_hash(fields.get("password", ""))
    journal.bad(now, "/login", fields)
    journal.good(now, "login", user, ip, "ok" if ok else "wrong password")
    return ok


def change_account(now, ip, who, fields):
    invoice, new = fields["invoice"], fields["account"]
    old, ACCOUNT[invoice] = ACCOUNT[invoice], new
    journal.bad(now, "/account", fields)
    journal.good(now, "change_account", who, ip, "ok", invoice=invoice, old_end=old[-4:], new_end=new[-4:])


class Site(BaseHTTPRequestHandler):
    def do_POST(self):
        fields = dict(parse_qsl(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()))
        ok = self.path == "/login" and login(datetime.datetime.now(datetime.timezone.utc), self.client_address[0], fields)
        self.send_response(200 if ok else 401)
        self.end_headers()
        self.wfile.write(b"hello\n" if ok else b"wrong name or password\n")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("http://127.0.0.1:8032  stop: Ctrl+C")
    HTTPServer(("127.0.0.1", 8032), Site).serve_forever()
