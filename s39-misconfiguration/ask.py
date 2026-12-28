"""Signs in and asks for one page.

  python3 ask.py anna /invoices/1001
  python3 ask.py nobody /admin
  python3 ask.py admin /admin/export PASSWORD    without a password it tries the one from the guide
"""
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "http://127.0.0.1:8039"
DIRECT = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def call(path, form=None, cookie=""):
    data = urllib.parse.urlencode(form).encode() if form else None
    try:
        return DIRECT.open(urllib.request.Request(SITE + path, data, {"Cookie": cookie}), timeout=5)
    except urllib.error.HTTPError as answer:
        return answer


def ask(who, path, password=None):
    """Returns the code and the text of the page."""
    cookie = ""
    if who != "nobody":
        password = password or ("admin" if who == "admin" else who + "-test")
        answer = call("/login", {"name": who, "password": password})
        if answer.status != 200:
            return answer.status, answer.read().decode()
        cookie = answer.headers["Set-Cookie"].split(";")[0]
    answer = call(path, cookie=cookie)
    return answer.status, answer.read().decode()


if __name__ == "__main__":
    print(*ask(*sys.argv[1:]))
