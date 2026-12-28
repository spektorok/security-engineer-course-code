"""The sign-in of the teapot shop with four kinds of second step, for lesson s05. Everyone in it is made up. This computer only.

    python3 shop.py             # a passkey exists, but the text message is still allowed as a spare way in
    python3 shop.py --strict    # whoever has a passkey signs in with the passkey only, support calls back

Open in Chrome:
    http://shop.localhost:8805          the shop: make a passkey and sign in with it
    http://shop-login.localhost:8806    a page that only pretends to be the shop: try the same key there
The scenes for the terminal are in relay.py."""
import base64
import hashlib
import hmac
import json
import secrets
import sys
import threading
import time
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import passkey

STRICT = "--strict" in sys.argv
RP_ID, ORIGIN = "shop.localhost", "http://shop.localhost:8805"
PAGES = Path(__file__).parent

SALT = secrets.token_bytes(16)


def digest(password):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), SALT, 600_000)   # lesson s04


USER = {"name": "anna", "digest": digest("anna-test"),
        "totp": "JBSWY3DPEHPK3PXP", "passkey": None,      # a made-up secret for the app with codes
        "birthday": "1990-05-14"}
TICKETS, SESSIONS = {}, {}                                 # half-finished sign-ins, finished sign-ins
PHONE = {"sms": None, "push": None, "call": None}                        # what Anna's phone shows, only for the lesson


def totp(secret, step):
    """The six digits in an authenticator app (RFC 6238): a shared secret and the number of the half-minute."""
    mark = hmac.new(base64.b32decode(secret), step.to_bytes(8, "big"), "sha1").digest()
    start = mark[-1] & 15
    return f"{(int.from_bytes(mark[start:start + 4], 'big') & 0x7fffffff) % 10 ** 6:06}"


def first_step(form):
    if form.get("name") != "anna" or not hmac.compare_digest(digest(form.get("password", "")), USER["digest"]):
        return 401, {"error": "wrong name or password"}
    factor = form.get("factor")
    if STRICT and USER["passkey"] and factor != "passkey":
        return 403, {"error": "this account signs in with a passkey only"}
    ticket = secrets.token_urlsafe(16)
    TICKETS[ticket] = state = {"factor": factor, "tries": 0}
    reply = {"ticket": ticket, "ask": factor}
    if factor == "sms":
        state["code"] = PHONE["sms"] = f"{secrets.randbelow(10 ** 6):06}"
    elif factor == "push":
        state["number"] = reply["number"] = f"{secrets.randbelow(90) + 10}"
        PHONE["push"] = ticket
    elif factor == "passkey":
        if not USER["passkey"]:
            return 409, {"error": "no passkey yet"}
        state["challenge"] = secrets.token_urlsafe(32)
        reply.update(challenge=state["challenge"], rpId=RP_ID, id=USER["passkey"]["id"])
    return 200, reply


def second_step(form):
    state = TICKETS.get(form.get("ticket"))
    if not state:
        return 401, {"error": "start again"}
    state["tries"] += 1
    if state["tries"] > 5:
        return 429, {"error": "too many tries"}
    factor, code, right = state["factor"], str(form.get("code", "")), False
    if factor == "sms":
        right = hmac.compare_digest(code, state["code"])
    elif factor == "totp":
        now = int(time.time()) // 30
        for step in (now, now - 1):                        # the clocks may differ a little
            if step > USER.get("last", 0) and hmac.compare_digest(code, totp(USER["totp"], step)):
                USER["last"], right = step, True           # one code works once
                break
    elif factor == "push":
        right = state.get("approved", False)
    elif factor == "passkey":
        reason = passkey.why_not(form["answer"], "webauthn.get", state["challenge"], ORIGIN, RP_ID, USER["passkey"])
        if reason:
            return 403, {"error": reason}
        right = True
    if not right:
        return 401, {"error": "not confirmed"}
    del TICKETS[form["ticket"]]
    sid = secrets.token_urlsafe(32)
    SESSIONS[sid] = "anna"
    return 200, {"welcome": "anna", "sid": sid}


def approve(form):
    """Anna's phone: she types the number she sees on the screen where she signs in."""
    state = TICKETS.get(PHONE["push"] or "")
    if not state or form.get("number") != state["number"]:
        return 403, {"error": "the number does not match"}
    state["approved"] = True
    return 200, {"ok": True}


def new_passkey(form):
    USER["making"] = secrets.token_urlsafe(32)
    return 200, {"challenge": USER["making"], "rpId": RP_ID}


def save_passkey(form):
    if not hmac.compare_digest(digest(form.get("password", "")), USER["digest"]):
        return 401, {"error": "wrong password"}
    if USER["passkey"]:                                    # otherwise a stolen password is enough to add a key
        return 403, {"error": "there is a key already, sign in with it first"}
    reason = passkey.why_not(form["answer"], "webauthn.create", USER.pop("making", ""), ORIGIN, RP_ID)
    if reason:
        return 403, {"error": reason}
    USER["passkey"] = {key: form[key] for key in ("id", "publicKey", "alg")}
    print(f"   saved for anna: {json.dumps(USER['passkey'])}", flush=True)
    return 200, {"saved": True}


def support(form):
    """A phone call to the help desk: "I have a new phone, please reset my second step"."""
    if STRICT:
        PHONE["call"] = "this is the shop. Did you ask to reset your second step?"
        return 403, {"error": "we will call the number in your profile first"}
    if form.get("birthday") != USER["birthday"]:           # the hole: a date of birth is not a secret
        return 403, {"error": "wrong date of birth"}
    USER["passkey"] = None
    return 200, {"done": "the old key is removed, make a new one"}


def clean(form):
    """Only for the lesson: every scene starts from the same place."""
    USER.update(passkey=None)
    USER.pop("last", None)
    PHONE.update(sms=None, push=None, call=None)
    return 200, {"ok": True}


ROUTES = {"/password": first_step, "/second": second_step, "/phone": approve, "/support": support,
          "/passkey/new": new_passkey, "/passkey/save": save_passkey, "/clean": clean}


class Shop(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    page = "shop.html"

    def do_GET(self):
        if self.path == "/phone":
            return self.answer(200, PHONE)
        if self.path == "/account":
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            name = SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None
            return self.answer(200, {"hello": name, "invoice": 1001, "sum": 120}) if name else self.answer(401, {"error": "sign in first"})
        self.answer(200, (PAGES / self.page).read_bytes()) if self.path == "/" else self.answer(404, {"error": "no such page"})

    def do_POST(self):
        form = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if self.path not in ROUTES:
            return self.answer(404, {"error": "no such page"})
        code, body = ROUTES[self.path](form)
        sid = body.pop("sid", None)
        self.answer(code, body, sid)

    def answer(self, code, body, sid=None):
        data = body if isinstance(body, bytes) else json.dumps(body).encode() + b"\n"
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8" if isinstance(body, bytes) else "application/json")
        if sid:
            self.send_header("Set-Cookie", f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")
        if code == 401:
            self.send_header("WWW-Authenticate", 'Form realm="shop"')
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        note = f"  {body['error']}" if isinstance(body, dict) and "error" in body else ""
        print(f"{code}  {self.command} {self.path}{note}", flush=True)

    def log_message(self, *a):
        pass


class Pretender(Shop):
    """The other page. It has no forwarding and no copy of the shop, only a button that asks for the shop's key."""
    page = "pretend.html"

    def do_POST(self):
        self.answer(404, {"error": "no such page"})


if __name__ == "__main__":
    threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", 8806), Pretender).serve_forever, daemon=True).start()
    print(ORIGIN, "passkey only" if STRICT else "text message still allowed", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8805), Shop).serve_forever()
