"""Two people, every door, one table. Start before.py or after.py, then: python3 test_doors.py
The exit code is 1 if a stranger got in, so a build can stop the release."""
import json
import sys
import urllib.error
import urllib.request

SITE = "http://127.0.0.1:8025"
DOORS = [  # every door of Boris's invoice; ME is the number of the person who asks
    ("GET", "/invoices/1002"),
    ("GET", "/invoices/1002/file"),
    ("POST", "/invoices/1002/send"),
    ("GET", "/users/ME/invoices/1002"),
]


def call(method, path, sid=None, data=None):
    request = urllib.request.Request(SITE + path, method=method, data=json.dumps(data).encode() if data else None)
    if sid:
        request.add_header("Cookie", sid)
    try:
        return urllib.request.urlopen(request, timeout=5)
    except urllib.error.HTTPError as error:
        return error


def login(name):
    answer = call("POST", "/login", data={"name": name, "password": name + "-test"})
    return answer.headers["Set-Cookie"].split(";")[0]


anna, boris = login("anna"), login("boris")
holes = 0
print(f"{'door of invoice 1002':<30}{'boris':>7}{'anna':>7}{'guest':>7}")
for method, path in DOORS:
    data = {"email": "test@example.com"} if method == "POST" else None
    # the stranger goes first: after a real delete by the owner everybody gets 404
    stranger = call(method, path.replace("ME", "501"), anna, data).status
    guest = call(method, path.replace("ME", "501"), None, data).status
    owner = call(method, path.replace("ME", "502"), boris, data).status
    ok = owner == 200 and stranger in (403, 404) and guest == 401
    holes += not ok
    print(f"{method + ' ' + path:<30}{owner:>7}{stranger:>7}{guest:>7}   {'ok' if ok else 'HOLE'}")

print("holes:", holes)
sys.exit(1 if holes else 0)
