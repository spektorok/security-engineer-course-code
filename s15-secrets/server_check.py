#!/usr/bin/env python3
"""The same check on the server. Put it in the server's repository as hooks/pre-receive.

It reads every new commit of a push. One key inside, and the server takes nothing: --no-verify does not reach this side.
"""
import re
import subprocess
import sys

PATTERNS = {
    "payment key (demo)": r"demopay_[0-9a-f]{24}",
    "AWS access key id": r"\bAKIA[0-9A-Z]{16}\b",
    "private key file": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


found = []
for line in sys.stdin:
    old, new, ref = line.split()
    if set(new) == {"0"}:   # a branch is being deleted
        continue
    for commit in git("rev-list", new, "--not", "--all").split():
        file = ""
        for text in git("show", "--unified=0", "--format=", commit).splitlines():
            if text.startswith("+++ b/"):
                file = text[6:]
            elif text.startswith("+"):
                found += [f"  {commit[:7]}  {file}: {name}" for name, p in PATTERNS.items() if re.search(p, text)]
if found:
    print("push stopped, there is a key in it:")
    print("\n".join(found))
    sys.exit(1)
