"""A tiny online shop for lesson s01. Everything in it is made up. It listens on this computer only.

    python3 shop.py

Each start builds a fresh folder "run":
    run/site/         everything in here is open to the internet
    run/access.log    who asked for what (the first lines are made up, the rest are yours)

The hole: somebody exported the orders for Olga, the accountant, and left the file inside run/site.
The fix is one command, and the shop keeps running:
    mv run/site/backup run/backup"""
import shutil
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

RUN = Path(__file__).resolve().parent / "run"
SITE = RUN / "site"
LOG = RUN / "access.log"

FILES = {
    "index.html": "<!doctype html><title>Teapot shop</title><h1>Teapot shop</h1><p>Clay teapot, 120</p>\n",
    "robots.txt": "User-agent: *\nDisallow: /backup/\n",
    "backup/orders-2026-11.csv": (
        "invoice,name,phone,address,sum\n"
        "1001,Anna Test,+000 555 0101,Test street 1,120\n"
        "1002,Boris Test,+000 555 0102,Test street 2,9400\n"
    ),
}


def ago(days):
    return time.strftime("%Y-%m-%d", time.localtime(time.time() - days * 86400))


# Lines that were in the log before the lesson: always the last few days, whenever you start the shop.
# The addresses belong to documentation ranges (RFC 5737).
EARLIER = f"""\
{ago(5)} 09:14:02  198.51.100.20  200  GET /
{ago(3)} 03:41:17  203.0.113.77   200  GET /robots.txt
{ago(3)} 03:41:19  203.0.113.77   200  GET /backup/orders-2026-11.csv
{ago(2)} 11:02:45  198.51.100.31  200  GET /
"""


def build():
    shutil.rmtree(RUN, ignore_errors=True)
    for name, text in FILES.items():
        file = SITE / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)
    LOG.write_text(EARLIER)


class Shop(SimpleHTTPRequestHandler):
    extensions_map = {".html": "text/html; charset=utf-8", ".txt": "text/plain", ".csv": "text/csv", "": "application/octet-stream"}

    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(SITE), **k)

    def list_directory(self, path):          # a folder without index.html: say nothing about what is inside
        self.send_error(404, "Not Found")

    def send_error(self, code, message=None, explain=None):
        body = b"<h1>No such page</h1>\n"
        self.log_request(code)
        self.send_response_only(code, "Not Found" if code == 404 else message)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_request(self, code="-", size="-"):
        code = getattr(code, "value", code)
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')}  {self.client_address[0]:14} {code}  {self.command} {self.path}"
        print(line, flush=True)
        with LOG.open("a") as log:
            log.write(line + "\n")

    def log_error(self, *a):
        pass


if __name__ == "__main__":
    build()
    print("http://127.0.0.1:8801", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8801), Shop).serve_forever()
