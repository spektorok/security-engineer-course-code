"""The sign-in service of Olga's company, lesson s10. Everyone in it is made up. It listens on this computer only.

    python3 company.py             # port 8081: one sign-in for all the programs of the company
    python3 company.py --scim      # the same, and it also tells the programs who has come, moved or left

Ask it to change people with admin.py."""
import json
import secrets
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.dont_write_bytecode = True
from tokens import openssl, sha256, sign

ME = "http://127.0.0.1:8081"
APPS = {"planner": 8073, "wiki": 8074}        # the programs the company has connected
SCIM_KEY = "training-scim-key"                    # a real one is long, random and kept as a secret, lesson s15
PEOPLE = {"olga": {"password": "olga-test", "group": "accounting", "active": True}}
SESSIONS, ASKED, CODES = {}, {}, {}
KEYS = tempfile.TemporaryDirectory()
PRIVATE, PUBLIC = f"{KEYS.name}/private.pem", f"{KEYS.name}/public.pem"


def tell(method, path, body):
    """SCIM: one and the same letter to every program."""
    for app, port in APPS.items():
        ask = urllib.request.Request(f"http://127.0.0.1:{port}{path}", json.dumps(body).encode(), method=method,
                                     headers={"Authorization": f"Bearer {SCIM_KEY}", "Content-Type": "application/scim+json"})
        try:
            code = urllib.request.urlopen(ask).status
        except urllib.error.HTTPError as answer:
            code = answer.code
        except OSError:
            code = "no answer"
        print(f"SCIM to {app}: {method} {path} {json.dumps(body)} -> {code}", flush=True)


class SignIn(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path == "/public.pem":
            return self.send(200, open(PUBLIC).read(), "text/plain")
        ask = dict(urllib.parse.parse_qsl(query))
        if path != "/authorize" or ask.get("redirect_uri") != f"http://127.0.0.1:{APPS.get(ask.get('client_id'))}/back":
            return self.send(400, "unknown program or a wrong return address")
        person = SESSIONS.get(self.headers.get("Cookie", "").partition("company=")[2].partition(";")[0])
        if person and PEOPLE[person]["active"]:   # already signed in today: no password, straight back
            print(f"{person} -> {ask['client_id']}: already signed in, no password", flush=True)
            return self.back(person, ask)
        number = secrets.token_urlsafe(8)
        ASKED[number] = ask
        self.send(200, f"""<!doctype html><title>Company sign-in</title>
<style>body{{font:18px system-ui;max-width:26em;margin:3em auto}}input,button{{font:inherit;margin:.3em 0;padding:.4em}}</style>
<h1>Company sign-in</h1><p>To open: {ask['client_id']}</p>
<form method="post" action="/authorize"><input type="hidden" name="number" value="{number}">
<input name="login" value="igor" aria-label="name"><br><input name="password" type="password" aria-label="password" placeholder="password"><br>
<button>Sign in</button></form><p>Training page. Everyone here is made up.</p>
""")

    def do_POST(self):
        form = dict(urllib.parse.parse_qsl(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()))
        step = {"/authorize": self.allow, "/token": self.token, "/admin": self.admin}.get(self.path)
        return step(form) if step else self.send(404, "no such page")

    def allow(self, form):
        person = PEOPLE.get(form.get("login"))
        if not person or form.get("number") not in ASKED or not secrets.compare_digest(person["password"], form.get("password", "")):
            return self.send(401, "wrong name or password\n", "text/plain")
        if not person["active"]:
            print(f"{form['login']}: 401, switched off", flush=True)
            return self.send(401, "this account is switched off\n", "text/plain")
        sid, ask = secrets.token_urlsafe(32), ASKED.pop(form["number"])
        SESSIONS[sid] = form["login"]
        print(f"{form['login']} -> {ask['client_id']}: signed in with a password", flush=True)
        self.back(form["login"], ask, Set_Cookie=f"company={sid}; HttpOnly; SameSite=Lax; Path=/")

    def back(self, person, ask, **headers):
        code = secrets.token_urlsafe(16)
        CODES[code] = (person, ask, time.time() + 60)
        self.send(302, "", Location=ask["redirect_uri"] + "?" + urllib.parse.urlencode({"code": code, "state": ask["state"]}), **headers)

    def token(self, form):
        person, ask, until = CODES.pop(form.get("code"), (None, None, 0))
        if time.time() > until or sha256(form.get("code_verifier", "")) != ask["code_challenge"]:
            return self.send(400, '{"error": "invalid_grant"}', "application/json")
        claims = {"iss": ME, "sub": person, "aud": ask["client_id"], "group": PEOPLE[person]["group"], "exp": int(time.time()) + 3600}
        self.send(200, json.dumps({"id_token": sign(claims, PRIVATE)}), "application/json")

    def admin(self, form):
        """What the staff office does. In a real company only an administrator may, with a second factor."""
        what, who = form["what"], form["who"]
        if what == "hire":
            PEOPLE[who] = {"password": f"{who}-test", "group": form["group"], "active": True}
            letter = ("POST", "/scim/Users", {"userName": who, "group": form["group"], "active": True})
        elif what == "move":
            PEOPLE[who]["group"] = form["group"]
            letter = ("PATCH", f"/scim/Users/{who}", {"Operations": [{"op": "replace", "path": "group", "value": form["group"]}]})
        else:
            PEOPLE[who]["active"] = False
            letter = ("PATCH", f"/scim/Users/{who}", {"Operations": [{"op": "replace", "path": "active", "value": False}]})
        print(f"admin: {what} {who} {form.get('group', '')}".rstrip(), flush=True)
        if "--scim" in sys.argv:
            tell(*letter)
        self.send(200, f"{who}: {PEOPLE[who]['group']}, active: {PEOPLE[who]['active']}\n", "text/plain")

    def send(self, code, text, kind="text/html", **headers):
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
    openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048", "-out", PRIVATE)
    openssl("pkey", "-in", PRIVATE, "-pubout", "-out", PUBLIC)
    print(ME, "tells the programs about people" if "--scim" in sys.argv else "signs people in, tells nobody", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", 8081), SignIn).serve_forever()
    except KeyboardInterrupt:
        KEYS.cleanup()
