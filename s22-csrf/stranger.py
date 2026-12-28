"""Somebody else's page, training only. One button, and a hidden form behind it.

  http://localhost:8122    a stranger: for a browser this is another site
  http://127.0.0.1:8122    a neighbor: the same site as the service, only the port is different
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = b"""<!doctype html><title>Holiday photos</title><h1>Holiday photos</h1>
<form method="post" action="http://127.0.0.1:8022/refund">
<input type="hidden" name="invoice" value="1002">
<input type="hidden" name="card" value="CARD-STRANGER">
<button>Show the photos</button></form>"""


class Stranger(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


print("http://localhost:8122 and http://127.0.0.1:8122", flush=True)
try:
    ThreadingHTTPServer(("127.0.0.1", 8122), Stranger).serve_forever()
except KeyboardInterrupt:
    pass
