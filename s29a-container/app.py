"""The invoice service of the course, one small file, to be packed into a container. Everyone in it is made up.

GET  /invoices/1001        the invoice
POST /invoices/1001/file   write the invoice into the shared folder, the way the real service writes a PDF"""
import json
import os
import pathlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = os.environ.get("HOST", "127.0.0.1")   # the Dockerfile sets 0.0.0.0: inside a container that means "for the port Docker opened"
OUT = pathlib.Path(os.environ.get("OUT", "/shared/pdf"))
INVOICES = {"1001": {"id": "1001", "owner": "anna", "sum": 120}}


class Service(BaseHTTPRequestHandler):
    def do_GET(self):
        self.route()

    def do_POST(self):
        self.route()

    def route(self):
        parts = self.path.strip("/").split("/")
        invoice = INVOICES.get(parts[1]) if len(parts) > 1 and parts[0] == "invoices" else None
        if not invoice:
            return self.answer(404, {"error": "no such invoice"})
        if self.command == "GET":
            return self.answer(200, invoice)
        try:
            (OUT / f"{invoice['id']}.txt").write_text(f"INVOICE {invoice['id']}\nTo: {invoice['owner']}\nTotal: {invoice['sum']}\n")
        except OSError as error:
            return self.answer(500, {"error": f"cannot save: {error.strerror}"})
        self.answer(200, {"saved": f"{invoice['id']}.txt"})

    def answer(self, code, data):
        self.send_response(code)
        self.end_headers()
        self.wfile.write((json.dumps(data) + "\n").encode())


if __name__ == "__main__":
    ThreadingHTTPServer((HOST, 8029), Service).serve_forever()
