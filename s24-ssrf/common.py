"""The invoice service from lessons s20 to s23. Now a client may put a logo on the invoice by giving its address.
The service goes to that address itself and puts what it finds into the PDF. Where it may go is decided
in the version files. Everyone and all the money are made up. It listens on this computer only."""
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

PORT = 8024
WE_FOLLOW = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class No(Exception):
    """The service refuses to go there."""


def pdf(lines):
    """A small real PDF made by hand, one line of text under another."""
    text = "BT /F1 14 Tf 60 760 Td 22 TL " + " ".join("(%s) Tj T*" % line.translate(
        {ord("("): r"\(", ord(")"): r"\)", ord("\\"): r"\\"}) for line in lines) + " ET"
    parts = ["<< /Type /Catalog /Pages 2 0 R >>", "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
             "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
             f"<< /Length {len(text)} >>\nstream\n{text}\nendstream", "<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>"]
    out, places = "%PDF-1.4\n", []
    for number, part in enumerate(parts, 1):
        places.append(len(out))
        out += f"{number} 0 obj\n{part}\nendobj\n"
    table = "".join(f"{place:010} 00000 n \n" for place in places)
    out += f"xref\n0 6\n0000000000 65535 f \n{table}trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n{len(out)}\n%%EOF\n"
    return out.encode("latin-1", "replace")


def serve(fetch):
    """fetch(address) goes to the address of the logo and returns its text, or raises No."""

    class Service(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlsplit(self.path)
            address = parse_qs(url.query).get("logo", [""])[0]
            if url.path != "/invoice.pdf":
                return self.answer(404, "text/plain", b"try /invoice.pdf?logo=address")
            try:
                logo = fetch(address)
            except No as reason:
                print(f"NO     {address}   {reason}", flush=True)
                return self.answer(400, "text/plain", f"no: {reason}".encode())
            except Exception as error:
                print(f"ERROR  {address}   {error}", flush=True)
                return self.answer(502, "text/plain", b"no: the logo did not load")
            print(f"WENT   {address}", flush=True)
            self.answer(200, "application/pdf", pdf([*logo.splitlines()[:5], "", "Invoice 1001, anna, 120 USD"]))

        def answer(self, code, kind, body):
            self.send_response(code)
            self.send_header("Content-Type", kind)
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}/invoice.pdf?logo=http://127.0.0.1:8324/anna.txt", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
    except KeyboardInterrupt:
        pass
