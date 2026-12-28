#!/usr/bin/env python3
"""Looks for keys in what is about to be committed. Put it in .git/hooks/pre-commit.

It reads the staged lines, not the files on disk, and stops the commit when it finds a key.
"""
import re
import subprocess
import sys

PATTERNS = {
    "payment key (demo)": r"demopay_[0-9a-f]{24}",
    "AWS access key id": r"\bAKIA[0-9A-Z]{16}\b",
    "private key file": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
}

diff = subprocess.run(["git", "diff", "--cached", "--unified=0"], capture_output=True, text=True).stdout
file, found = "", []
for line in diff.splitlines():
    if line.startswith("+++ b/"):
        file = line[6:]
    elif line.startswith("+"):
        for name, pattern in PATTERNS.items():
            if re.search(pattern, line):
                found.append(f"  {file}: {name}")
if found:
    print("commit stopped, there is a key in it:")
    print("\n".join(found))
    sys.exit(1)
