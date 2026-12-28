"""The server of the stranger. It answers with an empty picture and prints what came in the address. This computer only."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

PIXEL = b'<svg xmlns="http://www.w3.org/2000/svg" width="1" height="1"/>'


class Stranger(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/pic":
            print("the stranger got:", parse_qs(url.query).get("d", ["nothing"])[0], flush=True)
        self.send_response(200)
        self.send_header("Content-Type", "image/svg+xml")
        self.send_header("Content-Length", str(len(PIXEL)))
        self.end_headers()
        self.wfile.write(PIXEL)

    def log_message(self, *args):
        pass


print("server of the stranger: http://127.0.0.1:8130/", flush=True)
ThreadingHTTPServer(("127.0.0.1", 8130), Stranger).serve_forever()
