"""One build: an empty place, packages from requirements.txt, then start the program.
The same command every time: python3 build.py"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PYTHON = HERE / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
ENV = {
    **os.environ,
    "DEPLOY_KEY": "training-only-not-real",  # a build always has some keys around
    "PIP_CONFIG_FILE": os.devnull,  # ignore personal pip settings
    "PIP_DISABLE_PIP_VERSION_CHECK": "1",
    "PIP_NO_CACHE_DIR": "1",
}


def run(*command):
    code = subprocess.run([str(part) for part in command], cwd=HERE, env=ENV).returncode
    if code:
        print("BUILD STOPPED, nothing was started")
        sys.exit(code)


run(sys.executable, "-m", "venv", "--clear", "venv")
print("$ pip install -r requirements.txt", flush=True)
run(PYTHON, "-m", "pip", "install", "-r", "requirements.txt")
print("$ python app.py", flush=True)
run(PYTHON, "app.py")
