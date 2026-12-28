"""The invoice site over HTTPS, on this computer only. Everything is made up.

  python3 site.py chain.pem site-key.pem                    the real site, port 8019
  python3 site.py stranger.pem stranger-key.pem stranger    a stranger with the same name, port 8020

It reads the certificate once, when it starts. Most servers do the same.
"""
import ssl
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CHAIN, KEY = sys.argv[1:3]
STRANGER = sys.argv[3:] == ["stranger"]
PORT = 8020 if STRANGER else 8019
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(CHAIN, KEY)


class Site(BaseHTTPRequestHandler):
    def do_GET(self):
        password = self.headers.get("X-Password")
        if STRANGER:
            print("the stranger got the password:", password, flush=True)
        good = self.path == "/invoices/1001" or password == "demo-olga"
        code, text = (200, "invoice 1001, 120 USD") if self.path == "/invoices/1001" else (200, "report: 9520 USD") if good else (401, "who are you?")
        print(f"{code}  {self.path}", flush=True)
        body = f"{code}  {text}\n".encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    def finish_request(self, request, address):
        try:
            with context.wrap_socket(request, server_side=True) as safe:
                super().finish_request(safe, address)
        except (ssl.SSLError, ConnectionError) as error:
            print("---  the client hung up:", getattr(error, "reason", None) or type(error).__name__, flush=True)


print(f"https://invoices.localhost:{PORT}", "(stranger)" if STRANGER else "", flush=True)
Server(("127.0.0.1", PORT), Site).serve_forever()
