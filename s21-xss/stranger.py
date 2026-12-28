"""Somebody else's page, training only. Open http://127.0.0.1:8121 in the browser where Olga has signed in.
The port is different, so for a browser this is another origin. The cookie of Olga goes along, the answer stays hidden."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = b"""<!doctype html><title>Holiday photos</title><h1>Holiday photos</h1>
<script>fetch("http://127.0.0.1:8021/report", {credentials: "include"}).then(a => a.text()).then(t => document.body.append(t))
.catch(() => document.body.append("the browser did not give the answer to this page"))</script>"""


class Stranger(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


print("http://127.0.0.1:8121", flush=True)
try:
    ThreadingHTTPServer(("127.0.0.1", 8121), Stranger).serve_forever()
except KeyboardInterrupt:
    pass
