"""Small helpers for both pipelines: start the service, send a request."""
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "http://127.0.0.1:8028"


def ask(user, path):
    request = urllib.request.Request(SITE + path, headers={"Cookie": f"session=test-{user}"})
    try:
        with urllib.request.urlopen(request, timeout=5) as answer:
            return answer.status, answer.read().decode()
    except urllib.error.HTTPError as error:
        return error.code, error.read().decode()


def start(pull_request, env):
    """Runs the code of the pull request in its own process, with the environment we choose."""
    server = subprocess.Popen([sys.executable, "-u", "-B", "server.py", pull_request, "--quiet"], cwd=HERE, env=env)
    for _ in range(50):
        try:
            ask("anna", "/")
            return server
        except OSError:
            time.sleep(0.1)
    server.terminate()
    sys.exit("STOP   the service did not start")
