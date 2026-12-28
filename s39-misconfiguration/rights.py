"""The rights service, training only. It answers one question: may this person see this invoice?
Stop it with Ctrl+C in the middle of the lesson and look what the site does.
python3 rights.py --empty answers with an empty page: it works, but says nothing."""
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

OWNERS = {"1001": "anna", "1003": "anna", "1004": "boris"}


class Rights(BaseHTTPRequestHandler):
    def do_GET(self):
        ask = parse_qs(urlsplit(self.path).query)
        user, invoice = ask.get("user", [""])[0], ask.get("invoice", [""])[0]
        word = "yes" if user == "olga" or OWNERS.get(invoice) == user else "no"
        if "--empty" in sys.argv:
            word = ""
        print(f"may {user} see {invoice}? {word or '(empty)'}", flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(word.encode())

    def log_message(self, *args):
        pass


print("http://127.0.0.1:8139", flush=True)
try:
    ThreadingHTTPServer(("127.0.0.1", 8139), Rights).serve_forever()
except KeyboardInterrupt:
    pass
