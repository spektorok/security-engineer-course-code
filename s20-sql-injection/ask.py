"""Signs in and asks our own training service one question.

  python3 ask.py anna text "paper"      Anna searches in her invoices
  python3 ask.py anna min 100           only the invoices from this sum
  python3 ask.py olga sort sum          the report of the accountant
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "http://127.0.0.1:8020"


def call(path, sid="", data=None):
    request = urllib.request.Request(SITE + path, data=json.dumps(data).encode() if data else None, headers={"Cookie": sid})
    try:
        return urllib.request.urlopen(request, timeout=5)
    except urllib.error.HTTPError as error:
        return error


def login(name):
    answer = call("/login", data={"name": name, "password": name + "-test"})
    return answer.headers["Set-Cookie"].split(";")[0]


def ask(sid, what, value):
    page = "/report" if what == "sort" else "/search"
    answer = call(page + "?" + urllib.parse.urlencode({what: value}), sid)
    return answer.status, json.loads(answer.read())


if __name__ == "__main__":
    person, what, value = sys.argv[1:4]
    code, rows = ask(login(person), what, value)
    print(code, rows["error"] if isinstance(rows, dict) else f"found: {len(rows)}")
    for row in rows if isinstance(rows, list) else []:
        print("   ", *[str(x)[:20] + ("..." if len(str(x)) > 20 else "") for x in row.values()])
