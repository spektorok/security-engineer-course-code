"""Asks the service who may read its answers. Start one of the versions, then: python3 test_cors.py
The exit code is 1 if a stranger gets a permission, so a build can stop the release."""
import sys
import urllib.error
import urllib.request

SITE = "http://127.0.0.1:8023/report"
PANEL = "http://127.0.0.1:8123"

TESTS = [  # who asks, may they read?
    (PANEL, True),
    ("http://127.0.0.1:8223", False),
    ("http://127.0.0.1:81230", False),
    ("http://127.0.0.1:8123.evil.example", False),
    ("https://127.0.0.1:8123", False),
    ("null", False),
]


def permission(origin):
    try:
        answer = urllib.request.urlopen(urllib.request.Request(SITE, headers={"Origin": origin}), timeout=5)
    except urllib.error.HTTPError as error:
        answer = error
    return answer.headers.get("Access-Control-Allow-Origin")


bad = 0
for origin, may in TESTS:
    given = permission(origin)
    good = (given == origin) == may and given != "*"
    bad += not good
    print("ok  " if good else "HOLE", origin, "->", given or "no permission")
print("problems:", bad)
sys.exit(1 if bad else 0)
