"""Two pages on two other addresses, training only. The code of the pages is the same, the owners are not.

  http://127.0.0.1:8123    our new panel for the accountant
  http://127.0.0.1:8223    an old promo page, forgotten and taken over by a stranger
"""
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!doctype html><title>%s</title><h1>%s</h1>
<button onclick="ask()">Read the report</button> <button onclick="change()">Change invoice 1002</button><p id="out"></p>
<script>
const api = "http://127.0.0.1:8023", out = document.querySelector("#out");
function show(request) {
  request.then(answer => answer.text()).then(text => out.textContent = "I can read: " + text)
         .catch(() => out.textContent = "The browser did not give me the answer");
}
function ask() { show(fetch(api + "/report", {credentials: "include"})); }
function change() {
  show(fetch(api + "/invoice", {method: "PUT", credentials: "include",
       headers: {"Content-Type": "application/json"}, body: '{"invoice": 1002, "money": 9000}'}));
}
</script>"""


def handler(title):
    class Page(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write((PAGE % (title, title)).encode())

        def log_message(self, *args):
            pass
    return Page


promo = ThreadingHTTPServer(("127.0.0.1", 8223), handler("Old promo page"))
threading.Thread(target=promo.serve_forever, daemon=True).start()
print("our panel: http://127.0.0.1:8123, the old promo page: http://127.0.0.1:8223", flush=True)
try:
    ThreadingHTTPServer(("127.0.0.1", 8123), handler("Accountant panel")).serve_forever()
except KeyboardInterrupt:
    pass
