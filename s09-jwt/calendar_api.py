"""The calendar from lesson s07. It no longer asks the sign-in service about every token, it checks them itself.

    python3 calendar_api.py             # port 8072: it does what the token tells it to do
    python3 calendar_api.py --half      # port 8076: it reads who made the token, but any key from the list will do
    python3 calendar_api.py --fixed     # port 8074: five checks, and the key belongs to the one we wait for

Run tokens.py first. It listens on this computer only."""
import hashlib
import hmac
import json
import sys
import tempfile
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.dont_write_bytecode = True
from tokens import GUESTS, HERE, WORK, openssl, unb64

HALF, FIXED = "--half" in sys.argv, "--fixed" in sys.argv
KEYS = {WORK: HERE / "signin-public.pem", GUESTS: HERE / "guests-public.pem"}      # the list of public keys
EVENTS = {"anna": ["Mon 10:00 dentist", "Wed 19:00 yoga"], "boris": ["Tue 11:00 bank, loan 9400"]}


class Refuse(Exception):
    pass


def fits(alg, key, text, signature):
    """Does the signature fit the text and the key?"""
    if alg == "HS256":                            # one shared key on both sides, lesson s16
        return hmac.compare_digest(hmac.new(key.read_bytes(), text, hashlib.sha256).digest(), signature)
    if alg == "RS256":                            # a pair of keys, lesson s17
        with tempfile.NamedTemporaryFile() as file:
            file.write(signature)
            file.flush()
            return openssl("dgst", "-sha256", "-verify", str(key), "-signature", file.name, data=text).returncode == 0
    return False


def check_naive(head, claims, text, signature):
    if not any(fits(head["alg"], key, text, signature) for key in KEYS.values()):
        raise Refuse("the signature does not fit")


def check_half(head, claims, text, signature):
    if head["alg"] != "RS256":
        raise Refuse(f"alg is {head['alg']}, only RS256 is allowed")
    if claims["iss"] != WORK:
        raise Refuse(f"made by {claims['iss']}, not by our sign-in service")
    if not any(fits("RS256", key, text, signature) for key in KEYS.values()):
        raise Refuse("no key from the list fits")


def check_fixed(head, claims, text, signature):
    if head["alg"] != "RS256":
        raise Refuse(f"alg is {head['alg']}, only RS256 is allowed")
    if claims["iss"] != WORK:
        raise Refuse(f"made by {claims['iss']}, not by our sign-in service")
    if not fits("RS256", KEYS[WORK], text, signature):
        raise Refuse("the key of our sign-in service does not fit")
    if claims["aud"] != "calendar":
        raise Refuse(f"made for {claims['aud']}, not for the calendar")
    if claims["exp"] <= time.time():
        raise Refuse("too old")


class Calendar(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        try:
            claims = self.claims()
        except Refuse as why:
            return self.answer(401, "Unauthorized", {"error": "invalid_token"}, why)
        self.answer(200, "OK", {"events": EVENTS.get(claims["sub"], [])}, claims["sub"])

    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            claims = self.claims()
        except Refuse as why:
            return self.answer(401, "Unauthorized", {"error": "invalid_token"}, why)
        if "calendar.write" not in claims["scope"].split():
            return self.answer(403, "Forbidden", {"error": "insufficient_scope", "need": "calendar.write"}, claims["sub"])
        self.answer(200, "OK", {"added": True}, claims["sub"])

    def claims(self):
        kind, _, token = self.headers.get("Authorization", "").partition(" ")
        try:
            first, second, third = token.split(".")
            head, claims, signature = json.loads(unb64(first)), json.loads(unb64(second)), unb64(third)
            (check_fixed if FIXED else check_half if HALF else check_naive)(head, claims, f"{first}.{second}".encode(), signature)
        except (ValueError, KeyError):
            raise Refuse("this is not a token")
        return claims

    def answer(self, code, words, body, note):
        data = json.dumps(body).encode() + b"\n"
        self.send_response_only(code, words)
        if code == 401:
            self.send_header("WWW-Authenticate", 'Bearer error="invalid_token"')
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        print(f"{code}  {note}", flush=True)      # the reason stays in our log, the stranger does not get it

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port, about = (8074, "five checks") if FIXED else (8076, "reads iss, takes any key") if HALF else (8072, "believes the token")
    print(f"http://127.0.0.1:{port}", about, flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", port), Calendar).serve_forever()
    except KeyboardInterrupt:
        pass
