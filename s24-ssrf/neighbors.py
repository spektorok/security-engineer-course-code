"""Two more services on this computer, training only.

  http://127.0.0.1:8324    the store with logos, open to everybody
  http://127.0.0.1:8124    settings of the service for our engineers. No sign-in: "nobody from outside gets here"
"""
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Quiet(BaseHTTPRequestHandler):
    def answer(self, code, text, place=None):
        self.send_response(code)
        if place:
            self.send_header("Location", place)
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *args):
        pass


class Store(Quiet):
    def do_GET(self):
        if self.path == "/anna.txt":
            return self.answer(200, "*** ANNA FLOWERS ***")
        if self.path.startswith("/go?to="):  # a handy link of the store: it sends you to any address
            return self.answer(302, "", self.path[len("/go?to="):])
        self.answer(404, "no such logo")


class Settings(Quiet):
    def do_GET(self):
        print("internal settings were read by", self.client_address[0], flush=True)
        self.answer(200, "INTERNAL SETTINGS\ndatabase 10.0.0.5\nuser     invoices\npassword TRAINING-ONLY")


threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", 8324), Store).serve_forever, daemon=True).start()
print("logos: http://127.0.0.1:8324, internal settings: http://127.0.0.1:8124", flush=True)
try:
    ThreadingHTTPServer(("127.0.0.1", 8124), Settings).serve_forever()
except KeyboardInterrupt:
    pass
