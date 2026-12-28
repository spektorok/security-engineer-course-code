"""A small gate in front of two company apps. Runs on 127.0.0.1 only.

  python3 gate.py place    who is let in is decided by the network
  python3 gate.py login    decided once, the pass lives for one hour
  python3 gate.py every    decided on every request

Port 8013 plays the office network, port 8014 plays the internet.
"""
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

STATE = Path(__file__).parent / "state.json"
PLACES = {8013: "office", 8014: "internet"}
MODE = sys.argv[1] if len(sys.argv) > 1 else "every"
passes = {}


def by_place(place):
    if place == "office":
        return 200, "came from the office"
    return 403, "not from the office"


def by_facts(app, cookie, device_id, device_key):
    state = json.loads(STATE.read_text())
    rule = state["apps"].get(app)
    user = state["sessions"].get(cookie)
    device = state["devices"].get(device_id)
    if device and device["key"] != device_key:
        device = None

    if rule is None:
        return 404, "no such app"
    if user is None:
        return 401, "who are you?"
    if rule["group"] not in state["people"][user]:
        return 403, f"{user} is not in {rule['group']}"
    if device and device["lost"]:
        return 403, f"{device_id} is reported lost"
    if rule["company_device"] and device is None:
        return 403, "not a company device"
    if rule["company_device"] and not (device["encrypted"] and device["patched"]):
        return 403, f"{device_id} is not healthy"
    return 200, f"{user} + {device_id or 'unknown device'}"


def decide(place, app, cookie, device_id, device_key):
    if MODE == "place":
        return by_place(place)
    if MODE == "login":
        if passes.get((cookie, app), 0) > time.time():
            return 200, "has a pass"
        code, why = by_facts(app, cookie, device_id, device_key)
        if code == 200:
            passes[(cookie, app)] = time.time() + 3600
        return code, why
    return by_facts(app, cookie, device_id, device_key)


class Gate(BaseHTTPRequestHandler):
    def do_GET(self):
        place = PLACES[self.server.server_port]
        cookie = self.headers.get("Cookie", "").removeprefix("session=")
        code, why = decide(place, self.path, cookie,
                           self.headers.get("X-Device", ""), self.headers.get("X-Device-Key", ""))
        body = f"{code}  {why}\n".encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        print(f"{place:<9} {self.path:<12} {code}  {why}", flush=True)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"mode: {MODE}", flush=True)
    for port in PLACES:
        server = ThreadingHTTPServer(("127.0.0.1", port), Gate)
        threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
