"""The invoice service from lessons s20, s21 and s22. Now its report is also read by a page on another address.
Sign-in, the report and the journal live here; who may read the answers is decided in the version files.
Everyone and all the money are made up. It listens on this computer only."""
import json
import secrets
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl

PORT = 8023
PEOPLE = {"anna": "client", "boris": "client", "olga": "accountant"}  # the password is the name and -test
INVOICES = {1001: 120, 1002: 9400}
SESSIONS = {}  # the number in the cookie -> who it is

SIGN_IN = """<h1>Invoices</h1><form method="post" action="/login"><input name="name" placeholder="olga">
<input name="password" type="password" placeholder="olga-test"><button>Sign in</button></form>"""


def serve(who_may_read):
    """who_may_read(origin) returns the value for Access-Control-Allow-Origin, or None for no permission."""

    class Service(BaseHTTPRequestHandler):
        def name(self):
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None

        def do_GET(self):
            name = self.name()
            if self.path == "/report":
                if PEOPLE.get(name) != "accountant":
                    return self.answer(403, "the report is for the accountant only")
                return self.answer(200, f"report: {sum(INVOICES.values())} USD in {len(INVOICES)} invoices")
            self.answer(200, f"<h1>Invoices</h1><p>You are {name}.</p>" if name else SIGN_IN, html=True)

        def do_POST(self):
            form = dict(parse_qsl(self.body()))
            if self.path != "/login" or form.get("password") != form.get("name", "") + "-test" or form["name"] not in PEOPLE:
                return self.answer(403, "no")
            sid = secrets.token_urlsafe(32)
            SESSIONS[sid] = form["name"]
            self.answer(303, "", html=True, extra={"Location": "/", "Set-Cookie": f"sid={sid}; HttpOnly; SameSite=Lax; Path=/"})

        def do_PUT(self):
            if PEOPLE.get(self.name()) != "accountant":
                return self.answer(403, "only the accountant may change an invoice")
            if self.headers.get("Content-Type") != "application/json":
                return self.answer(415, "JSON only")
            new = json.loads(self.body())
            INVOICES[int(new["invoice"])] = int(new["money"])
            self.answer(200, f"invoice {int(new['invoice'])} is now {int(new['money'])} USD")

        def do_OPTIONS(self):
            self.answer(204, "", extra={"Access-Control-Allow-Methods": "GET, PUT", "Access-Control-Allow-Headers": "Content-Type"})

        def body(self):
            return self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()

        def answer(self, code, text, html=False, extra={}):
            origin = self.headers.get("Origin")
            permission = who_may_read(origin) if origin else None
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8" if html else "text/plain; charset=utf-8")
            self.send_header("Vary", "Origin")
            if permission:
                self.send_header("Access-Control-Allow-Origin", permission)
                self.send_header("Access-Control-Allow-Credentials", "true")
            for key, value in extra.items():
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(text.encode())
            if not html:
                self.journal(code, text, origin, permission)

        def journal(self, code, text, origin, permission):
            print(f"{self.command} {self.path}  {code}  {text}", flush=True)
            print(f"    Origin: {origin or '-'}", flush=True)
            for key in ("Access-Control-Request-Method", "Access-Control-Request-Headers"):
                if key in self.headers:
                    print(f"    {key}: {self.headers[key]}", flush=True)
            print(f"    answer: Access-Control-Allow-Origin: {permission or '-'}", flush=True)

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
    except KeyboardInterrupt:
        pass
