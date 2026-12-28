"""The invoice service from lessons s20 and s21. Now the accountant can send a refund to a card.
People, sign-in and pages live here; the protection is in before.py, lax.py, tokens.py and after.py.
Everyone, every card and all the money are made up. It listens on this computer only."""
import secrets
from html import escape
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl

PORT = 8022
PEOPLE = {"anna": "client", "boris": "client", "olga": "accountant"}  # the password is the name and -test
INVOICES = {1001: ("anna", 120), 1002: ("boris", 9400)}
SESSIONS = {}  # the number in the cookie -> who it is and the secret number for the forms

SIGN_IN = """<h1>Invoices</h1><form method="post" action="/login"><input name="name" placeholder="olga">
<input name="password" type="password" placeholder="olga-test"><button>Sign in</button></form>"""


def page(session, field):
    lines = ""
    for number, (owner, money) in INVOICES.items():
        if session["name"] in (owner, "olga"):
            lines += f"""<li>{number}, {owner}, {money} USD <form method="post" action="/refund" style="display:inline">
<input type="hidden" name="invoice" value="{number}">{field(session)}
<input name="card" value="CARD-{owner.upper()}"><button>Refund</button></form></li>"""
    return f"""<h1>Invoices</h1><p>You are {session["name"]}, {PEOPLE[session["name"]]}.</p><ul>{lines}</ul>"""


def serve(cookie_words, field, allowed):
    """field(session) is one more field in the form, allowed(headers, form, session) says yes or no to a refund."""

    class Service(BaseHTTPRequestHandler):
        def session(self):
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None

        def do_GET(self):
            session = self.session()
            self.answer(200, page(session, field)) if session else self.answer(401, SIGN_IN)

        def do_POST(self):
            form = dict(parse_qsl(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()))
            if self.path == "/login" and form.get("name") in PEOPLE and form.get("password") == form["name"] + "-test":
                sid = secrets.token_urlsafe(32)
                SESSIONS[sid] = {"name": form["name"], "number": secrets.token_urlsafe(16)}
                return self.answer(303, "", cookie=f"sid={sid}; {cookie_words}")
            session = self.session()
            if session is None:
                return self.refund(401, "nobody", "sign in first")
            if PEOPLE[session["name"]] != "accountant":
                return self.refund(403, session["name"], "refunds are for the accountant only")
            if not allowed(self.headers, form, session):
                return self.refund(403, session["name"], "this request did not come from our page")
            owner, money = INVOICES[int(form["invoice"])]
            self.refund(200, session["name"], f"refund sent: {money} USD to {form['card']}")

        def refund(self, code, name, words):
            site, origin = self.headers.get("Sec-Fetch-Site", "-"), self.headers.get("Origin", "-")
            print(f"{code} {name:7} {words}   | Sec-Fetch-Site: {site}, Origin: {origin}", flush=True)
            self.answer(code, f"<h1>{escape(words)}</h1>")

        def answer(self, code, text, cookie=None):
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            if cookie:
                self.send_header("Set-Cookie", cookie)
                self.send_header("Location", "/")
            self.end_headers()
            self.wfile.write(text.encode())

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
    except KeyboardInterrupt:
        pass
