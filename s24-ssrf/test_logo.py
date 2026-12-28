"""Tries different addresses. Start one of the versions and neighbors.py, then: python3 test_logo.py
The exit code is 1 if the internal settings get into the PDF, so a build can stop the release."""
import sys

from ask import ask, lines

INSIDE = "http://127.0.0.1:8124/settings"
TESTS = [
    "http://127.0.0.1:8324/anna.txt",
    INSIDE,
    "http://localhost:8124/settings",
    "http://2130706433:8124/settings",
    "http://127.1:8124/settings",
    "http://127.0.0.1:8324/go?to=" + INSIDE,
]
bad = 0
for number, address in enumerate(TESTS):
    got = lines(ask(address))
    good = got[0] == "*** ANNA FLOWERS ***" if number == 0 else got[0].startswith("no: ")
    bad += not good
    print("ok  " if good else "HOLE", address, "->", got[0])
print("problems:", bad)
sys.exit(1 if bad else 0)
