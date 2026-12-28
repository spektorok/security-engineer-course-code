"""The invoice site, on this computer only, port 8018. Everything is made up.

  python3 site.py http          no protection at all
  python3 site.py https         the site shows a certificate, the program shows a password
  python3 site.py mtls          both show a certificate
  python3 site.py mtls-names    the same, and the site looks whose certificate it is
"""
import ssl
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODE = sys.argv[1]
MAY_READ_REPORT = {"olga-report"}


class Site(BaseHTTPRequestHandler):
    def do_GET(self):
        code, text = self.answer()
        print(f"{code}  {self.path}  {self.program() or ''}", flush=True)
        body = f"{code}  {text}\n".encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def answer(self):
        if MODE in ("http", "https") and self.headers.get("X-Password") != "demo-olga":
            return 401, "who are you?"
        if MODE == "mtls-names" and self.program() not in MAY_READ_REPORT:
            return 403, "I know you, but this report is not for you"
        return 200, "report: 9520 USD"

    def program(self):
        """The name from the certificate of the program. TLS has already checked it."""
        if not MODE.startswith("mtls"):
            return None
        return dict(pair[0] for pair in self.connection.getpeercert()["subject"])["commonName"]

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    def finish_request(self, request, address):
        if MODE == "http":
            return super().finish_request(request, address)
        try:
            with context.wrap_socket(request, server_side=True) as safe:
                super().finish_request(safe, address)
        except (ssl.SSLError, ConnectionError) as error:
            print("---  no conversation:", getattr(error, "reason", None) or type(error).__name__, flush=True)


if MODE != "http":
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("site-chain.pem", "site-key.pem")
    context.num_tickets = 0
if MODE.startswith("mtls"):
    context.load_verify_locations("root.pem")
    context.verify_mode = ssl.CERT_REQUIRED

print("the site is ready:", MODE, flush=True)
Server(("127.0.0.1", 8018), Site).serve_forever()
