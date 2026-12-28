"""A program the company uses, lesson s10. It has no passwords of its own.

    python3 app.py planner             # http://127.0.0.1:8073
    python3 app.py wiki            # http://127.0.0.1:8074
    python3 app.py planner --close     # and when a person is switched off, their open sessions are closed

Start company.py first."""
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

COMPANY = "http://127.0.0.1:8081"
NAME = sys.argv[1]
PORT = {"planner": 8073, "wiki": 8074}[NAME]
CLOSE = "--close" in sys.argv
SCIM_KEY = "training-scim-key"
SHELF = {     # what a department may read in this program
    "planner": {"sales": "plans of the sales team", "accounting": "plans of the accounting team, salaries"},
    "wiki": {"sales": "articles for sales", "accounting": "articles for accounting"},
}[NAME]
USERS, SESSIONS, WAITING = {}, {}, {}


class App(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path == "/login":
            state, secret = secrets.token_urlsafe(8), secrets.token_urlsafe(32)
            WAITING[state] = secret
            ask = {"response_type": "code", "client_id": NAME, "redirect_uri": f"http://127.0.0.1:{PORT}/back", "scope": "openid",
                   "state": state, "code_challenge": sha256(secret), "code_challenge_method": "S256"}
            return self.send(302, "", Location=f"{COMPANY}/authorize?" + urllib.parse.urlencode(ask, safe=":/"))
        if path == "/back":
            return self.back(dict(urllib.parse.parse_qsl(query)))
        person = SESSIONS.get(self.headers.get("Cookie", "").partition(f"{NAME}=")[2].partition(";")[0])
        print(f"{200 if person else 401}  {path}  {person or 'nobody'}", flush=True)
        if not person:
            return self.send(401, f'<h1>{NAME}</h1><p><a href="/login">Sign in with the company account</a></p>\n')
        user = USERS[person]
        self.send(200, f"<h1>{NAME}</h1><p>{html.escape(person)}, {user['group']}. You can read: {SHELF[user['group']]}.</p>\n")

    def back(self, got):
        form = {"code": got.get("code"), "code_verifier": WAITING.pop(got.get("state"), "")}
        token = json.load(urllib.request.urlopen(f"{COMPANY}/token", urllib.parse.urlencode(form).encode()))["id_token"]
        said, why = read(token), why_not(token, COMPANY, PUBLIC.name)
        if why or said["aud"] != NAME or not USERS.get(said["sub"], {"active": True})["active"]:
            return self.send(401, "please sign in again\n")
        USERS[said["sub"]] = {"group": said["group"], "active": True}
        sid = secrets.token_urlsafe(32)
        SESSIONS[sid] = said["sub"]
        self.send(302, "", Location="/", Set_Cookie=f"{NAME}={sid}; HttpOnly; SameSite=Lax; Path=/")

    def do_POST(self):
        self.scim(lambda body: (body["userName"], {"group": body["group"], "active": body["active"]}), 201)

    def do_PATCH(self):
        self.scim(lambda body: (self.path.rpartition("/")[2], {one["path"]: one["value"] for one in body["Operations"]}))

    def scim(self, parse, code=200):
        """A letter from the company: a person has come, moved or left."""
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
        if not secrets.compare_digest(self.headers.get("Authorization", ""), f"Bearer {SCIM_KEY}"):
            return self.send(401, "")
        person, news = parse(body)
        USERS.setdefault(person, {"group": "", "active": True}).update(news)
        if CLOSE and not USERS[person]["active"]:
            for sid in [sid for sid, one in SESSIONS.items() if one == person]:
                del SESSIONS[sid]
        left = sum(one == person for one in SESSIONS.values())
        print(f"SCIM  {person} {json.dumps(news)}, open sessions: {left}", flush=True)
        self.send(code, "")

    def send(self, code, text, **headers):
        self.send_response_only(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(text.encode())))
        for name, value in headers.items():
            self.send_header(name.replace("_", "-"), value)
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    PUBLIC = tempfile.NamedTemporaryFile()
    PUBLIC.write(urllib.request.urlopen(f"{COMPANY}/public.pem").read())
    PUBLIC.flush()
    print(f"{NAME} http://127.0.0.1:{PORT}", "closes sessions" if CLOSE else "", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), App).serve_forever()
    except KeyboardInterrupt:
        pass
