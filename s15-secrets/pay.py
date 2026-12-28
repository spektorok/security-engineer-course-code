"""A pretend payment service on 127.0.0.1:8015. Keys are made up.

  python3 pay.py               start the service
  python3 pay.py new           issue one more key
  python3 pay.py off K1        switch a key off
  python3 pay.py list          keys, who used each of them and when
"""
import json
import secrets
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

HERE = Path(__file__).parent
KEYS = HERE / "keys.json"
LOG = HERE / "pay.log"


def load():
    return json.loads(KEYS.read_text()) if KEYS.exists() else {}


def save(keys):
    KEYS.write_text(json.dumps(keys, indent=2) + "\n")


def new():
    keys = load()
    name = f"K{len(keys) + 1}"
    keys[name] = {"key": "demopay_" + secrets.token_hex(12), "on": True}
    save(keys)
    print(f"{name}  {keys[name]['key']}")


def off(name):
    keys = load()
    keys[name]["on"] = False
    save(keys)
    print(f"{name} is off")


def show():
    lines = [line.split() for line in LOG.read_text().splitlines()] if LOG.exists() else []
    for name, item in load().items():
        last = {line[3]: line[0] for line in lines if line[1] == name}   # program: when it last came with this key
        who = ", ".join(f"{agent} at {when}" for agent, when in sorted(last.items(), key=lambda q: q[1], reverse=True))
        print(f"{name}  {'on ' if item['on'] else 'off'}  last used by: {who or 'nobody'}")


class Pay(BaseHTTPRequestHandler):
    def do_POST(self):
        given = self.headers.get("Authorization", "").removeprefix("Bearer ")
        name = next((n for n, k in load().items() if secrets.compare_digest(k["key"], given)), None)
        on = name is not None and load()[name]["on"]
        form = parse_qs(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode())
        to = form.get("to", ["nobody"])[0]
        code, text = (200, f"refund sent, 120 USD, to {to}") if on else (401, "this key does not work")
        with LOG.open("a") as log:
            agent = self.headers.get("User-Agent", "-")
            log.write(f"{time.strftime('%H:%M:%S')} {name or '?'} {code} {agent}\n")
        body = f"{code}  {text}\n".encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "run"
    if action == "run":
        HTTPServer(("127.0.0.1", 8015), Pay).serve_forever()
    elif action == "new":
        new()
    elif action == "off":
        off(sys.argv[2])
    elif action == "list":
        show()
    else:
        sys.exit(__doc__)
