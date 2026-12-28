"""Two services for lesson s07. Everyone in them is made up. They listen on this computer only.

    python3 services.py

Port 8071, the sign-in service: it knows Anna's password, asks her for permission and gives out tokens.
Port 8072, the calendar: it keeps Anna's events and does not know her password at all.
The program that asks for access is in planner.py."""
import base64
import hashlib
import html
import json
import secrets
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PEOPLE = {"anna": "anna-test"}                    # a real service keeps a slow hash here, lesson s04
APPS = {"planner": {"name": "Planner", "back": "http://127.0.0.1:8073/back"}}     # filled in when the app was registered
MEANING = {"calendar.read": "read your calendar", "calendar.write": "add and change events"}
CODE_LIFE, TOKEN_LIFE = 60, 3600                  # seconds

ASKED = {}      # the number of a request -> what the app asked for in step 1
CODES = {}      # one-time code -> what it was given for
TOKENS = {}     # access token -> whose it is, for which app, for what, until when
EVENTS = {"anna": ["Mon 10:00 dentist", "Wed 19:00 yoga"]}


def sha256(text):
    """The hash in the form used in links: letters, digits, minus and underscore."""
    return base64.urlsafe_b64encode(hashlib.sha256(text.encode()).digest()).decode().rstrip("=")


class Base(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def form(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
        return dict(urllib.parse.parse_qsl(body))

    def send(self, code, data, kind="application/json", **headers):
        body = (json.dumps(data) + "\n" if kind == "application/json" else data).encode()
        self.send_response_only(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for name, value in headers.items():
            self.send_header(name.replace("_", "-"), value)
        self.end_headers()
        self.wfile.write(body)

    def say(self, text):
        print(f"{self.name:9} {text}", flush=True)

    def log_message(self, *a):
        pass


class SignIn(Base):
    name = "sign-in"

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path != "/authorize":
            return self.send(404, {"error": "no such page"})
        ask = dict(urllib.parse.parse_qsl(query))
        app = APPS.get(ask.get("client_id"))
        if not app or ask.get("redirect_uri") != app["back"]:
            self.say("400 unknown app or a wrong return address")
            return self.send(400, {"error": "unknown app or a wrong return address"})
        number = secrets.token_urlsafe(8)
        ASKED[number] = ask
        self.say(f"step 2: {app['name']} asks for {ask['scope']}")
        wishes = "".join(f"<li>{html.escape(MEANING.get(s, s))}</li>" for s in ask["scope"].split())
        self.send(200, f"""<!doctype html><title>Sign-in service</title>
<style>body{{font:18px system-ui;max-width:26em;margin:3em auto}}input,button{{font:inherit;margin:.3em 0;padding:.4em}}</style>
<h1>{app['name']} wants to</h1><ul>{wishes}</ul>
<form method="post" action="/authorize"><input type="hidden" name="number" value="{number}">
<input name="login" value="anna" aria-label="name"><br><input name="password" type="password" aria-label="password" placeholder="password"><br>
<button name="answer" value="allow">Sign in and allow</button> <button name="answer" value="deny">No</button></form>
<p>Training page. Anna is made up.</p>
""", "text/html")

    def do_POST(self):
        step = {"/authorize": self.allow, "/token": self.token, "/check": self.check, "/remove": self.remove}
        step.get(self.path, lambda form: self.send(404, {"error": "no such page"}))(self.form())

    def who(self, form):
        real = PEOPLE.get(form.get("login"), "")
        return form["login"] if real and secrets.compare_digest(real, form.get("password", "")) else None

    def allow(self, form):
        """Step 3: Anna said yes. The browser carries a one-time code back to the app."""
        ask, person = ASKED.get(form.get("number")), self.who(form)
        if not ask or not person:
            return self.send(401, {"error": "wrong name or password"})
        del ASKED[form["number"]]
        if form.get("answer") != "allow":
            answer = {"error": "access_denied"}
        else:
            code = secrets.token_urlsafe(16)
            CODES[code] = {"person": person, "ask": ask, "until": time.time() + CODE_LIFE}
            answer = {"code": code}
        self.say(f"step 3: {person} says {form.get('answer')}")
        answer["state"] = ask.get("state", "")
        self.send(302, "", "text/plain", Location=ask["redirect_uri"] + "?" + urllib.parse.urlencode(answer))

    def token(self, form):
        """Step 4: a one-time code becomes an access token."""
        given = CODES.get(form.get("code"))
        if not given or time.time() > given["until"]:
            return self.refuse("the code is unknown, used or too old")
        ask = given["ask"]
        if form.get("client_id") != ask["client_id"] or form.get("redirect_uri") != ask["redirect_uri"]:
            return self.refuse("the code was given to another app")
        if "code_challenge" in ask:
            if sha256(form.get("code_verifier", "")) != ask["code_challenge"]:
                return self.refuse("the secret does not match")
        del CODES[form["code"]]
        token = secrets.token_urlsafe(32)
        TOKENS[token] = {"person": given["person"], "app": ask["client_id"], "scope": ask["scope"], "until": time.time() + TOKEN_LIFE}
        self.say(f"step 4: 200 token for {ask['scope']}")
        self.send(200, {"access_token": token, "token_type": "Bearer", "expires_in": TOKEN_LIFE, "scope": ask["scope"]}, Cache_Control="no-store")

    def refuse(self, why):
        self.say(f"step 4: 400 {why}")
        self.send(400, {"error": "invalid_grant", "error_description": why})

    def check(self, form):
        """The calendar asks: whose token is this, and what is it for?"""
        known = TOKENS.get(form.get("token"))
        self.send(200, dict(known, active=True) if known and time.time() < known["until"] else {"active": False})

    def remove(self, form):
        """Step 7: Anna takes the access back. Her password stays the same."""
        person = self.who(form)
        if not person:
            return self.send(401, {"error": "wrong name or password"})
        for token in [t for t, one in TOKENS.items() if (one["person"], one["app"]) == (person, form.get("app"))]:
            del TOKENS[token]
        self.say(f"step 7: {person} removed {form.get('app')}")
        self.send(200, {"removed": form.get("app")})


class Calendar(Base):
    name = "calendar"

    def allowed(self, need):
        """Two questions, like in lesson s03: do I know this token, and is this inside what Anna allowed?"""
        kind, _, token = self.headers.get("Authorization", "").partition(" ")
        body = urllib.parse.urlencode({"token": token}).encode()
        found = json.load(urllib.request.urlopen("http://127.0.0.1:8071/check", body))
        if kind != "Bearer" or not found["active"]:
            self.say(f"401 {self.command} {self.path}")
            return self.send(401, {"error": "invalid_token"}, WWW_Authenticate="Bearer")
        if need not in found["scope"].split():
            self.say(f"403 {self.command} {self.path}, the token is for {found['scope']}")
            return self.send(403, {"error": "insufficient_scope", "need": need})
        self.say(f"200 {self.command} {self.path}, {found['app']} for {found['person']}")
        return found["person"]

    def do_GET(self):
        person = self.allowed("calendar.read")
        if person:
            self.send(200, {"events": EVENTS[person]})

    def do_POST(self):
        event = self.form().get("event", "")
        person = self.allowed("calendar.write")
        if person:
            EVENTS[person].append(event)
            self.send(200, {"events": EVENTS[person]})


if __name__ == "__main__":
    for port, service in ((8071, SignIn), (8072, Calendar)):
        threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", port), service).serve_forever, daemon=True).start()
    print("sign-in service http://127.0.0.1:8071, calendar http://127.0.0.1:8072", flush=True)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
