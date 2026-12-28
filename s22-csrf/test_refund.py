"""Asks for a refund in different ways. Start one of the versions, then: python3 test_refund.py
The exit code is 1 if a foreign request gets through, so a build can stop the release."""
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "http://127.0.0.1:8022"
OURS, STRANGER = SITE, "http://localhost:8122"


class Stay(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def call(path, form=None, headers={}):
    data = urllib.parse.urlencode(form).encode() if form else None
    try:
        return urllib.request.build_opener(Stay).open(urllib.request.Request(SITE + path, data, headers), timeout=5)
    except urllib.error.HTTPError as answer:
        return answer


cookie = call("/login", {"name": "olga", "password": "olga-test"}).headers["Set-Cookie"].split(";")[0]
found = re.search(r'name="number" value="([^"]+)"', call("/", headers={"Cookie": cookie}).read().decode())
number = found.group(1) if found else ""

TESTS = [  # what we pretend, headers, the number in the form, may it pass?
    ("our page", {"Sec-Fetch-Site": "same-origin", "Origin": OURS}, number, True),
    ("our page, an old browser", {"Origin": OURS}, number, True),
    ("no number in the form", {"Sec-Fetch-Site": "same-origin", "Origin": OURS}, "", False),
    ("a neighbor who knows the number", {"Sec-Fetch-Site": "same-site", "Origin": "http://127.0.0.1:8122"}, number, False),
    ("a stranger, an old browser", {"Origin": STRANGER}, number, False),
]
bad = 0
for name, headers, given, may in TESTS:
    code = call("/refund", {"invoice": 1001, "card": "CARD-ANNA", "number": given}, {"Cookie": cookie, **headers}).status
    good = (code == 200) == may
    bad += not good
    print("ok  " if good else "HOLE", code, name)
print("problems:", bad)
sys.exit(1 if bad else 0)
