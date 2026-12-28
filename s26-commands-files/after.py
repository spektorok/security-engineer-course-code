# Fixed version: the name from the browser is not used anywhere.
# The server makes its own name, starts the program without a shell and says itself what the file is.
import re
import secrets
import subprocess
import sys

from common import IMGINFO, WORK, serve

UPLOADS = WORK / "uploads"
MAX_BYTES = 1_000_000
PNG = b"\x89PNG\r\n\x1a\n"


def upload(name, content):
    if len(content) > MAX_BYTES:
        return 413, {}, b"too big\n"
    if not content.startswith(PNG):  # look inside, the name proves nothing
        return 415, {}, b"only PNG pictures\n"

    avatar_id = secrets.token_hex(16)  # 1. our own name, the browser's name is not used
    path = UPLOADS / f"{avatar_id}.png"
    path.write_bytes(content)

    # 2. a list of arguments and no shell: the path stays one argument
    result = subprocess.run(
        [sys.executable, str(IMGINFO), "--", str(path)], capture_output=True, text=True, timeout=5
    )
    if result.returncode != 0:
        path.unlink()
        return 415, {}, b"broken picture\n"
    return 200, {"Content-Type": "text/plain"}, f"{result.stdout}id={avatar_id}\n".encode()


def download(query):
    avatar_id = query.get("id", "")
    path = UPLOADS / f"{avatar_id}.png"
    if not re.fullmatch(r"[0-9a-f]{32}", avatar_id) or not path.is_file():
        return 404, {}, b"not found\n"
    headers = {
        "Content-Type": "image/png",  # 3. we say what it is
        "X-Content-Type-Options": "nosniff",  # and the browser must not guess
        "Content-Security-Policy": "default-src 'none'; sandbox",
    }
    return 200, headers, path.read_bytes()


if __name__ == "__main__":
    serve(upload, download)
