"""One server with two programs, lesson s35a. Everything is made up and listens on this computer only.

    python3 server.py               # the shop on port 8830, and a panel on 8831 that somebody forgot
    python3 server.py --firewall    # the same server, strangers may knock on 8830 only

Nobody listens on 8832: ask there to see what a closed port says.
A real firewall lives in the system or in the cloud and needs an administrator. Here its part is played by
this file: it sits on all three ports first, and whoever is not in the list gets no answer at all."""
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FIREWALL = "--firewall" in sys.argv
ALLOW = {8830}                                   # from outside: the shop and nothing else

PAGES = {
    8830: "Teapot shop. Clay teapot, 120",
    8831: "Orders panel, for our own people\n1001  Anna Test   120\n1002  Boris Test  9400",
}


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGES[self.server.server_port].encode() + b"\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        print(f"{self.server.server_port}  answered {self.client_address[0]}", flush=True)

    def log_message(self, *a):
        pass


class Server(ThreadingHTTPServer):
    dropped = []

    def process_request(self, connection, address):
        if FIREWALL and self.server_port not in ALLOW:
            print(f"{self.server_port}  dropped {address[0]}, no answer", flush=True)
            return self.dropped.append(connection)          # keep quiet: no page, no refusal
        super().process_request(connection, address)


if __name__ == "__main__":
    for port in (8830, 8831, 8832) if FIREWALL else PAGES:
        threading.Thread(target=Server(("127.0.0.1", port), Page).serve_forever, daemon=True).start()
    for port in PAGES:
        print(f"listening on 127.0.0.1:{port}", flush=True)
    print("firewall:", f"only {sorted(ALLOW)} from outside" if FIREWALL else "none", flush=True)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
