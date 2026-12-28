# Shared part of the training profile site: folders, form parsing, HTTP plumbing.
# Runs only on 127.0.0.1. All files and "secrets" here are invented.
import shutil
from email.parser import BytesParser
from email.policy import HTTP
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"  # created again on every start, safe to delete
IMGINFO = HERE / "imginfo.py"  # plays the part of ImageMagick or ExifTool


def fresh_folders():
    shutil.rmtree(WORK, ignore_errors=True)
    (WORK / "uploads").mkdir(parents=True)
    (WORK / "site").mkdir()
    (WORK / "site" / "index.html").write_text("<h1>Profiles: the real home page</h1>\n")
    (WORK / "demo-secret.txt").write_text("DB_PASSWORD=training-only-not-real\n")


def read_form_file(headers, body):
    """Take the file from a multipart form. The browser chooses both name and content."""
    raw = b"Content-Type: " + headers["Content-Type"].encode() + b"\r\n\r\n" + body
    for part in BytesParser(policy=HTTP).parsebytes(raw).iter_parts():
        if part.get_filename():
            return part.get_filename(), part.get_payload(decode=True)
    return None, b""


def serve(upload, download, port=8026):
    """upload(name, content) and download(query) return (status, headers, bytes)."""
    own = f"127.0.0.1:{port}"

    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, headers, data):
            self.send_response(status)
            for key, value in headers.items():
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(data)
            print(f"{self.command} {self.path} {status}", flush=True)

        def foreign(self):
            # the vulnerable version can run commands, so other sites in the same
            # browser must not reach it: only our own Host and Origin are accepted
            origin = self.headers.get("Origin")
            return self.headers.get("Host") != own or origin not in (None, f"http://{own}")

        def do_GET(self):
            url = urlsplit(self.path)
            if self.foreign():
                return self.reply(403, {}, b"training guard: foreign request\n")
            if url.path == "/":
                return self.reply(200, {"Content-Type": "text/html"}, (WORK / "site" / "index.html").read_bytes())
            if url.path == "/avatar":
                query = {key: values[0] for key, values in parse_qs(url.query).items()}
                return self.reply(*download(query))
            self.reply(404, {}, b"not found\n")

        def do_POST(self):
            if self.foreign():
                return self.reply(403, {}, b"training guard: foreign request\n")
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            name, content = read_form_file(self.headers, body)
            if self.path != "/avatar" or not name:
                return self.reply(400, {}, b"send a form with a file\n")
            self.reply(*upload(name, content))

        def log_message(self, *args):
            pass

    fresh_folders()
    print(f"training site: http://{own}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
