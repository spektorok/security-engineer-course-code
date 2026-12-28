"""We stand in the place of a thief inside a pod of our own training cluster and ask four questions.

    python3 ask.py key       # whose key lies in this pod
    python3 ask.py secret    # does Kubernetes give us the password of the database
    python3 ask.py db        # does the database answer us at all
    python3 ask.py rows      # with the password: every invoice"""
import base64
import json
import os
import pathlib
import ssl
import sys
import time
import urllib.error
import urllib.request

KEYS = pathlib.Path(os.environ.get("KEYS", "/var/run/secrets/kubernetes.io/serviceaccount"))   # Kubernetes puts the key here itself
API = os.environ.get("API", "https://kubernetes.default.svc")
DB_AT = os.environ.get("DB_AT", "http://db:8000")
NAMESPACE = "shop"


def get(address, headers=None, trust=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(address, headers=headers or {}), timeout=3, context=trust) as answer:
            return answer.status, json.loads(answer.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def api(what):
    """One question to the API server with the key of this pod."""
    if not (KEYS / "token").exists():
        return 0, {"message": "there is no key in this pod"}
    trust = ssl.create_default_context(cafile=KEYS / "ca.crt") if API.startswith("https") else None
    return get(f"{API}/api/v1/namespaces/{NAMESPACE}/{what}", {"Authorization": "Bearer " + (KEYS / "token").read_text()}, trust)


def password():
    code, answer = api("secrets/db-password")
    return (code, base64.b64decode(answer["data"]["password"]).decode()) if code == 200 else (code, answer["message"])


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else ""
    if question == "key":
        if not (KEYS / "token").exists():
            sys.exit("there is no key in this pod")
        middle = (KEYS / "token").read_text().split(".")[1]
        print("the key says:", json.loads(base64.urlsafe_b64decode(middle + "=="))["sub"])
    elif question == "secret":
        code, words = password()
        print(f"{code} {words}" if code else words)
    elif question in ("db", "rows"):
        headers = {"X-Password": password()[1]} if question == "rows" else {}
        start = time.time()
        try:
            code, answer = get(DB_AT + "/invoices", headers)
            print("db answered", code, json.dumps(answer))
        except OSError:
            print(f"db did not answer, waited {time.time() - start:.0f} seconds")
    else:
        sys.exit(__doc__)
