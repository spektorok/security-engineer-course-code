"""Planner, lesson s07: a program on Anna's laptop. It wants to read her calendar and must not see her password.

    python3 planner.py             # without PKCE: whoever brings the code first gets the token
    python3 planner.py --pkce      # with PKCE: the code is worth nothing without Planner's secret

Start services.py first. Planner stops after every step and waits for Enter, so that you can look around."""
import json
import secrets
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.dont_write_bytecode = True                    # leave no extra folder behind
from services import sha256

PKCE = "--pkce" in sys.argv
SIGN_IN, CALENDAR, BACK = "http://127.0.0.1:8071", "http://127.0.0.1:8072", "http://127.0.0.1:8073/back"


def call(url, form=None, token=None):
    """Sends a request, gives back the code and the text of the answer."""
    data = urllib.parse.urlencode(form).encode() if form else None
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, headers)) as answer:
            return answer.status, json.load(answer)
    except urllib.error.HTTPError as answer:
        return answer.code, json.load(answer)


class Back(BaseHTTPRequestHandler):
    """The return address: the browser brings the answer here."""
    got = {}

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path == "/back":
            Back.got = dict(urllib.parse.parse_qsl(query))
        body = b"<!doctype html><title>Planner</title><h1>Planner has got the answer</h1><p>You can go back to the program.</p>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def stop(text):
    input(f"   [Enter] {text}\n")


ask = {"response_type": "code", "client_id": "planner", "redirect_uri": BACK, "scope": "calendar.read", "state": secrets.token_urlsafe(8)}
change = {"grant_type": "authorization_code", "client_id": "planner", "redirect_uri": BACK}
if PKCE:
    secret = secrets.token_urlsafe(32)
    ask.update(code_challenge=sha256(secret), code_challenge_method="S256")
    change["code_verifier"] = secret
    print("step 0. The secret stays here:         ", secret)
    print("        its hash goes into the link:   ", ask["code_challenge"], "\n")

print("step 1. Open this link in the browser:\n")
print(f"{SIGN_IN}/authorize?" + urllib.parse.urlencode(ask, safe=":/") + "\n", flush=True)

server = HTTPServer(("127.0.0.1", 8073), Back)
while not Back.got:
    server.handle_request()
server.server_close()
if Back.got.get("state") != ask["state"]:
    sys.exit("This is not the answer to my question. Stop.")
if "code" not in Back.got:
    sys.exit("Anna said no. Stop.")
print("step 3. The browser brought a one-time code:", Back.got["code"], flush=True)

stop("change the code for a token")
code, answer = call(f"{SIGN_IN}/token", dict(change, code=Back.got["code"]))
print("step 4.", code, json.dumps(answer), flush=True)
if code != 200:
    sys.exit("Planner is left without access.")
token = answer["access_token"]

stop("read the calendar")
print("step 5.", *call(f"{CALENDAR}/events", token=token), flush=True)
stop("try to add an event")
print("step 6.", *call(f"{CALENDAR}/events", {"event": "Fri 09:00 buy Planner Pro"}, token), flush=True)
stop("read the calendar once more")
print("step 7.", *call(f"{CALENDAR}/events", token=token), flush=True)
