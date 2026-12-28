"""Writes the exact version and the hash of its file: python3 lock.py demo-money 1.4.0
Real projects use a tool for this: pip-compile, uv, Poetry, npm."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
name, version = sys.argv[1:]
wheel = HERE / "registry" / f"{name.replace('-', '_')}-{version}-py3-none-any.whl"
sha = hashlib.sha256(wheel.read_bytes()).hexdigest()
(HERE / "requirements.txt").write_text(
    f"--no-index\n--find-links registry\n{name}=={version} --hash=sha256:{sha}\n"
)
print((HERE / "requirements.txt").read_text(), end="")
