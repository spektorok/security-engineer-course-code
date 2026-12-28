"""Two services for lesson s08, as in s07. Everyone in them is made up. They listen on this computer only.

    python3 services.py

Port 8071, the sign-in service: it knows people and gives out tokens. New here: the word openid and a second token.
Port 8072, the calendar: it opens to an access token made for it."""
import html
import json
import secrets
import sys
import tempfile
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.dont_write_bytecode = True
from tokens import openssl, read, sha256, sign, why_not

ME, HOUR = "http://127.0.0.1:8071", 3600
PEOPLE = {      # a real service keeps a slow hash of the password, lesson s04. The address is typed by the person
    "anna": {"password": "anna-test", "email": "anna@mail.example"},
    "kot77": {"password": "kot-test", "email": "kot77@mail.example"},
}
APPS = {        # filled in when an app is registered: its name and the only addresses for the answer
    "planner": {"name": "Planner", "back": [f"http://127.0.0.1:{port}/back" for port in (8073, 8077, 8078)]},
    "photos": {"name": "Photo Album", "back": ["http://127.0.0.1:8079/back"]},
}
MEANING = {"openid": "know that it is you", "email": "see your e-mail address", "calendar.read": "read your calendar"}
EVENTS = {"anna": ["Mon 10:00 dentist", "Wed 19:00 yoga"]}
ASKED, CODES = {}, {}
KEYS = tempfile.TemporaryDirectory()
PRIVATE, PUBLIC = f"{KEYS.name}/private.pem", f"{KEYS.name}/public.pem"


class Base(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def form(self):
        return dict(urllib.parse.parse_qsl(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()))

    def send(self, code, data, kind="application/json", **headers):
        body = (json.dumps(data) + "\n" if kind == "application/json" else data).encode()
        self.send_response_only(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for name, value in headers.items():
            self.send_header(name.replace("_", "-"), value)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


class SignIn(Base):
    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path == "/public.pem":
            return self.send(200, open(PUBLIC).read(), "text/plain")
        ask = dict(urllib.parse.parse_qsl(query))
        app = APPS.get(ask.get("client_id"))
        if path != "/authorize" or not app or ask.get("redirect_uri") not in app["back"] or "code_challenge" not in ask:
            return self.send(400, {"error": "unknown app, a wrong return address or no PKCE"})
        number = secrets.token_urlsafe(8)
        ASKED[number] = ask
        wishes = "".join(f"<li>{html.escape(MEANING.get(s, s))}</li>" for s in ask["scope"].split())
        self.send(200, f"""<!doctype html><title>Sign-in service</title>
<style>body{{font:18px system-ui;max-width:26em;margin:3em auto}}input,button{{font:inherit;margin:.3em 0;padding:.4em}}</style>
<h1>{app['name']} wants to</h1><ul>{wishes}</ul>
<form method="post" action="/authorize"><input type="hidden" name="number" value="{number}">
<input name="login" value="anna" aria-label="name"><br><input name="password" type="password" aria-label="password" placeholder="password"><br>
<button>Sign in and allow</button></form><p>Training page. Everyone here is made up.</p>
""", "text/html")

    def do_POST(self):
        form = self.form()
        step = {"/authorize": self.allow, "/token": self.token, "/profile": self.profile}.get(self.path)
        return step(form) if step else self.send(404, {"error": "no such page"})

    def who(self, form):
        person = PEOPLE.get(form.get("login"))
        return form["login"] if person and secrets.compare_digest(person["password"], form.get("password", "")) else None

    def allow(self, form):
        person = self.who(form)
        if not person or form.get("number") not in ASKED:
            return self.send(401, {"error": "wrong name or password"})
        ask, code = ASKED.pop(form["number"]), secrets.token_urlsafe(16)
        CODES[code] = (person, ask, time.time() + 60)
        self.send(302, "", "text/plain", Location=ask["redirect_uri"] + "?" + urllib.parse.urlencode({"code": code, "state": ask["state"]}))

    def token(self, form):
        """Step 4. For the word openid there is a second token: it is for the app itself and says who has signed in."""
        person, ask, until = CODES.pop(form.get("code"), (None, None, 0))
        if time.time() > until or form.get("client_id") != ask["client_id"] or sha256(form.get("code_verifier", "")) != ask["code_challenge"]:
            return self.send(400, {"error": "invalid_grant"})
        until = int(time.time()) + HOUR
        answer = {"token_type": "Bearer", "expires_in": HOUR}
        scope = ask["scope"].split()
        door = {"aud": "calendar", "scope": "calendar.read"} if "calendar.read" in scope else {"aud": "sign-in", "scope": "email"}
        answer["access_token"] = sign({"iss": ME, "sub": person, **door, "exp": until}, PRIVATE)
        if "openid" in scope:
            claims = {"iss": ME, "sub": person, "aud": ask["client_id"], "email": PEOPLE[person]["email"], "nonce": ask.get("nonce"), "exp": until}
            answer["id_token"] = sign(claims, PRIVATE)
        self.send(200, answer, Cache_Control="no-store")

    def profile(self, form):
        """People write their address themselves, and this service does not check it. Some real ones do not check either."""
        person = self.who(form)
        if not person:
            return self.send(401, {"error": "wrong name or password"})
        PEOPLE[person]["email"] = form["email"]
        self.send(200, {"sub": person, "email": form["email"]})


class Calendar(Base):
    def do_GET(self):
        token = self.headers.get("Authorization", "").partition(" ")[2]
        why = why_not(token, ME, PUBLIC)
        if not why and read(token)["aud"] != "calendar":
            why = f"made for {read(token)['aud']}, not for the calendar"
        print(f"calendar  {401 if why else 200}  {why or read(token)['sub']}", flush=True)
        if why:
            return self.send(401, {"error": "invalid_token"})
        self.send(200, {"events": EVENTS.get(read(token)["sub"], [])})


if __name__ == "__main__":
    openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048", "-out", PRIVATE)
    openssl("pkey", "-in", PRIVATE, "-pubout", "-out", PUBLIC)
    for port, service in ((8071, SignIn), (8072, Calendar)):
        threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", port), service).serve_forever, daemon=True).start()
    print("sign-in service http://127.0.0.1:8071, calendar http://127.0.0.1:8072", flush=True)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        KEYS.cleanup()
