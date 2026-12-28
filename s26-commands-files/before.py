# VULNERABLE ON PURPOSE. Training only, 127.0.0.1 only. Stop it after the lesson.
# Three mistakes about one thing: the file NAME that a stranger sent.
import mimetypes
import subprocess
import sys

from common import IMGINFO, WORK, serve


def upload(name, content):
    # mistake 1: the name leads to the disk, "../" leads out of the folder
    path = f"uploads/{name}"
    (WORK / path).write_bytes(content)

    # mistake 2: the name becomes a part of a command line
    command = f"{sys.executable} '{IMGINFO}' {path}"
    result = subprocess.run(command, shell=True, cwd=WORK, capture_output=True, text=True)
    return 200, {"Content-Type": "text/plain"}, (result.stdout + result.stderr).encode()


def download(query):
    path = WORK / f"uploads/{query.get('file', '')}"
    if not path.is_file():
        return 404, {}, b"not found\n"
    # mistake 3: the end of the name decides what the file is: .html becomes our page
    kind = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return 200, {"Content-Type": kind}, path.read_bytes()


if __name__ == "__main__":
    serve(upload, download)
