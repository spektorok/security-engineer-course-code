"""Accepts a payment notice only with a correct HMAC. Runs on 127.0.0.1:8016.

The sender puts HMAC-SHA256 of the body into the header X-Tag.
"""
import hashlib
import hmac
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

KEY = (Path(__file__).parent / "mac.key").read_text().strip().encode()


class Inbox(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        ours = hmac.new(KEY, body, hashlib.sha256).hexdigest()
        theirs = self.headers.get("X-Tag", "")
        if hmac.compare_digest(ours.encode(), theirs.encode()):
            code, text = 200, "accepted: " + body.decode().splitlines()[-1]
        else:
            code, text = 401, "wrong tag, not read"
        answer = f"{code}  {text}\n".encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(answer)))
        self.end_headers()
        self.wfile.write(answer)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8016), Inbox).serve_forever()
