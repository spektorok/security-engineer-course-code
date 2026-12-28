"""An app on a phone, lesson s08: it goes through the five steps of s07 and saves the tokens it has got.

    python3 phone.py planner anna       # the name of an app and the name of a person

It plays the browser too and types the training password itself. It saves <app>-<person>.id and <app>-<person>.access"""
import json
import re
import secrets
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True
from services import APPS, PEOPLE
from tokens import read, sha256

SIGN_IN = "http://127.0.0.1:8071"
WISH = {"planner": "openid email calendar.read", "photos": "openid email"}
app, person = sys.argv[1:]
back, secret = APPS[app]["back"][0], secrets.token_urlsafe(32)


class Stay(urllib.request.HTTPRedirectHandler):
    """Do not go to the return address, only read it."""
    def redirect_request(self, *a):
        return None


def post(path, form):
    return urllib.request.build_opener(Stay).open(SIGN_IN + path, urllib.parse.urlencode(form).encode())


ask = {"response_type": "code", "client_id": app, "redirect_uri": back, "scope": WISH[app], "state": "-", "nonce": secrets.token_urlsafe(8),
       "code_challenge": sha256(secret), "code_challenge_method": "S256"}
page = urllib.request.urlopen(f"{SIGN_IN}/authorize?" + urllib.parse.urlencode(ask)).read().decode()
try:
    post("/authorize", {"number": re.search(r'name="number" value="(.+?)"', page)[1], "login": person, "password": PEOPLE[person]["password"]})
except urllib.error.HTTPError as answer:
    code = urllib.parse.parse_qs(urllib.parse.urlparse(answer.headers["Location"]).query)["code"][0]
both = json.load(post("/token", {"grant_type": "authorization_code", "client_id": app, "redirect_uri": back, "code": code, "code_verifier": secret}))
for name, ending in (("access_token", "access"), ("id_token", "id")):
    open(f"{app}-{person}.{ending}", "w").write(both[name])
    print(f"{app}-{person}.{ending}", json.dumps(read(both[name]), indent=2))
