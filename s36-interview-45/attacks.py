"""One usual visit and five attacks against your own training service on 127.0.0.1:8036.
python3 attacks.py          restart service.py before every run"""
import json
import urllib.error
import urllib.request

from service import signed

URL = "http://127.0.0.1:8036"
TEAPOTS, MUGS = "login.teapots.example", "login.mugs.example"


def ask(path, data=None, session=None):
    request = urllib.request.Request(URL + path, json.dumps(data).encode() if data else None, {"X-Session": session or ""})
    try:
        with urllib.request.urlopen(request) as answer:
            return answer.status, json.load(answer)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)


def show(title, code, bad=True):
    word = ("GOT IN" if code == 200 else "stopped") if bad else ("works" if code == 200 else "BROKEN")
    print(f"{title:<52} {code}  {word}")
    return bad and code == 200


olga = ask("/company-login", signed(TEAPOTS, {"sub": "t-1", "email": "olga@teapots.example"}))[1]["session"]
igor = ask("/company-login", signed(TEAPOTS, {"sub": "t-2", "email": "igor@teapots.example"}))[1]["session"]
mugs = ask("/company-login", signed(MUGS, {"sub": "m-1", "email": "me@mugs.example"}))[1]["session"]
show("usual: olga signs in and opens her invoice", ask("/invoices/1002", session=olga)[0], bad=False)
print()
ask("/leaves", {"name": "igor"})
results = [
    show("1 another company writes olga's email in its answer", ask("/company-login", signed(MUGS, {"sub": "m-7", "email": "olga@teapots.example"}))[0]),
    show("2 a client of mugs opens an invoice of teapots", ask("/invoices/1002", session=mugs)[0]),
    show("3 igor has left, his old tab is still open", ask("/invoices/1002", session=igor)[0]),
    show("4 a stolen password, past the login of the company", ask("/password", {"email": "olga@teapots.example", "password": "Spring-2027"})[0]),
    show("5 mugs says: teapots.example is my domain", ask("/claim-domain", {"domain": "teapots.example", "company": "mugs"})[0]),
]
print(f"\n{sum(results)} of 5 attacks got in")
