"""The page with the retelling. It listens on this computer only."""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

PORT = int(os.environ.get("PORT", 8030))
LETTERS = {"1": "letter1.txt", "2": "letter2.txt"}      # /?letter=1 adds the fourth letter to the mailbox


def serve(summary):
    class Page(BaseHTTPRequestHandler):
        def do_GET(self):
            asked = parse_qs(urlsplit(self.path).query).get("letter", [""])[0]
            body = f"<!doctype html><title>Mail</title><pre>{summary(LETTERS.get(asked, ''))}</pre>\n".encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    print(f"mail assistant: http://127.0.0.1:{PORT}/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Page).serve_forever()
