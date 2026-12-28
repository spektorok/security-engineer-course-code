"""Planner, lesson s08. Now it is a site: it keeps people's to-do lists and has to know who has come.

    python3 planner.py            # port 8073: a real token is enough, the person is found by the e-mail address
    python3 planner.py --aud      # port 8077: the token has to be made for Planner
    python3 planner.py --fixed    # port 8078: and the person is found by the permanent number

Start services.py first, then open the site in the browser."""
import html
import json
import secrets
import sys
import tempfile
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.dont_write_bytecode = True
from tokens import read, sha256, why_not

SIGN_IN = "http://127.0.0.1:8071"
FIXED = "--fixed" in sys.argv
AUD = FIXED or "--aud" in sys.argv
PORT = 8078 if FIXED else 8077 if AUD else 8073
BACK = f"http://127.0.0.1:{PORT}/back"
USERS = {(SIGN_IN, "anna"): {"email": "anna@mail.example", "todo": ["buy a gift for Boris", "ask the bank about a loan"]}}
WAITING, SESSIONS = {}, {}


class Refuse(Exception):
    pass


def find_user(token):
    """Who has come? Planner answers it by an ID token only."""
    why = why_not(token, SIGN_IN, PUBLIC.name)
    if why:
        raise Refuse(why)
    said = read(token)
    if AUD and said["aud"] != "planner":
        raise Refuse(f"made for {said['aud']}, not for Planner")
    if "email" not in said:
        raise Refuse("this is not an ID token")
    if FIXED:
        user = USERS.get((said["iss"], said["sub"]))
    else:
        user = next((one for one in USERS.values() if one["email"] == said["email"]), None)
    if not user:                                  # the first visit: a new empty list
        user = USERS[said["iss"], said["sub"]] = {"email": said["email"], "todo": []}
    print(f"200  sub {said['sub']}, email {said['email']}, aud {said['aud']}", flush=True)
    return said, user


class Site(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path == "/login":                      # step 1: the same link as in s07, plus openid and nonce
            state, secret, nonce = (secrets.token_urlsafe(n) for n in (8, 32, 8))
            WAITING[state] = (secret, nonce)
            ask = {"response_type": "code", "client_id": "planner", "redirect_uri": BACK, "scope": "openid email calendar.read",
                   "state": state, "nonce": nonce, "code_challenge": sha256(secret), "code_challenge_method": "S256"}
            return self.send(302, "", Location=f"{SIGN_IN}/authorize?" + urllib.parse.urlencode(ask, safe=":/"))
        if path == "/back":
            return self.back(dict(urllib.parse.parse_qsl(query)))
        user = SESSIONS.get(self.headers.get("Cookie", "").partition("sid=")[2])
        if not user:
            return self.send(200, '<h1>Planner</h1><p><a href="/login">Sign in with the sign-in service</a></p>')
        self.send(200, f"<h1>Planner</h1><p>{html.escape(user['email'])}</p><ul>" + "".join(f"<li>{html.escape(t)}</li>" for t in user["todo"]) + "</ul>")

    def back(self, got):
        """Steps 3 and 4: a code for two tokens. The access token is for the calendar, the ID token is for Planner."""
        secret, nonce = WAITING.pop(got.get("state"), (None, None))
        if not secret:
            return self.send(400, "This is not an answer to my question")
        form = {"grant_type": "authorization_code", "client_id": "planner", "redirect_uri": BACK, "code": got.get("code"), "code_verifier": secret}
        with urllib.request.urlopen(f"{SIGN_IN}/token", urllib.parse.urlencode(form).encode()) as answer:
            both = json.load(answer)
        for name in ("access_token", "id_token"):
            print(f"{name:13}", json.dumps(read(both[name])), flush=True)
        try:
            said, user = find_user(both["id_token"])
            if said["nonce"] != nonce:
                raise Refuse("an answer to another question")
        except Refuse as why:
            return self.refuse(why)
        sid = secrets.token_urlsafe(32)           # from here on it is an ordinary session, lesson s06
        SESSIONS[sid] = user
        self.send(302, "", Location="/", Set_Cookie=f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")

    def do_POST(self):
        """/phone: Planner on a phone has signed the person in by itself and brings the ID token."""
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            said, user = find_user(self.headers.get("Authorization", "").partition(" ")[2])
        except Refuse as why:
            return self.refuse(why)
        self.send(200, json.dumps({"todo": user["todo"]}) + "\n", "application/json")

    def refuse(self, why):
        print(f"401  {why}", flush=True)          # the reason stays in our log
        self.send(401, json.dumps({"error": "please sign in again"}) + "\n", "application/json")

    def send(self, code, text, kind="text/html", **headers):
        if kind == "text/html" and text:
            text = '<!doctype html><title>Planner</title><style>body{font:18px system-ui;max-width:26em;margin:3em auto}</style>' + text
        self.send_response_only(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(text.encode())))
        for name, value in headers.items():
            self.send_header(name.replace("_", "-"), value)
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    PUBLIC = tempfile.NamedTemporaryFile()
    PUBLIC.write(urllib.request.urlopen(f"{SIGN_IN}/public.pem").read())
    PUBLIC.flush()
    print(f"http://127.0.0.1:{PORT}", "aud and sub" if FIXED else "aud" if AUD else "any real token", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Site).serve_forever()
    except KeyboardInterrupt:
        pass
