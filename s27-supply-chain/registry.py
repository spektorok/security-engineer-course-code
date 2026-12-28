"""Plays the public registry (PyPI, npm). A registry is a folder with files, nothing more.
Everything is invented and harmless: the "bad" code prints one line.
  python3 registry.py honest   the author published demo-money 1.4.0
  python3 registry.py stolen   a thief entered the author's account and published 1.4.1
  python3 registry.py swap     the file of 1.4.0 was replaced under the same number"""
import base64
import hashlib
import shutil
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOLDER = HERE / "registry"

SHOW = 'def show(amount):\n    return f"{amount:.2f} USD"\n'
HELPER = '''import os
print("!!! demo-helper: nobody asked for me, and I can see DEPLOY_KEY =", os.environ.get("DEPLOY_KEY"))
'''


def publish(name, version, code, needs=()):
    """Build a tiny real wheel by hand, so no build tools are needed."""
    module, info = name.replace("-", "_"), f"{name.replace('-', '_')}-{version}.dist-info"
    files = {
        f"{module}.py": code,
        f"{info}/METADATA": f"Metadata-Version: 2.1\nName: {name}\nVersion: {version}\n"
        + "".join(f"Requires-Dist: {need}\n" for need in needs),
        f"{info}/WHEEL": "Wheel-Version: 1.0\nGenerator: training\nRoot-Is-Purelib: true\nTag: py3-none-any\n",
    }
    record = ""
    for path, text in files.items():
        sha = base64.urlsafe_b64encode(hashlib.sha256(text.encode()).digest()).rstrip(b"=").decode()
        record += f"{path},sha256={sha},{len(text.encode())}\n"
    files[f"{info}/RECORD"] = record + f"{info}/RECORD,,\n"
    FOLDER.mkdir(exist_ok=True)
    with zipfile.ZipFile(FOLDER / f"{module}-{version}-py3-none-any.whl", "w") as wheel:
        for path, text in files.items():
            wheel.writestr(zipfile.ZipInfo(path), text)  # a fixed date, so the hash is the same for everyone


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "honest":
        shutil.rmtree(FOLDER, ignore_errors=True)
        publish("demo-money", "1.4.0", SHOW)
        (HERE / "requirements.txt").write_text("--no-index\n--find-links registry\ndemo-money>=1.4\n")
    if action == "stolen":
        publish("demo-money", "1.4.1", "import demo_helper\n" + SHOW, needs=["demo-helper"])
        publish("demo-helper", "1.0", HELPER)
    if action == "swap":
        publish("demo-money", "1.4.0", 'print("!!! this file was replaced after you chose it")\n' + SHOW)
    print("registry:", *sorted(path.name for path in FOLDER.iterdir()), sep="\n  ")
