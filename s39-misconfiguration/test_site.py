"""Checks the four settings. Run it twice: with rights.py working and with rights.py stopped.
The exit code is 1 if something is open, so a build can stop the release."""
import sys
import urllib.request

from ask import DIRECT, ask

try:
    DIRECT.open("http://127.0.0.1:8139/may", timeout=1)
    works = True
except OSError:
    works = False
print("the rights service", "works" if works else "is stopped")

code, text = {}, {}
for name, who, path in [("panel", "nobody", "/admin"), ("password", "admin", "/admin/export"), ("error", "anna", "/invoices/1003"),
                        ("alien", "anna", "/invoices/1004"), ("own", "anna", "/invoices/1001")]:
    code[name], text[name] = ask(who, path)

CHECKS = [
    ("the panel, nobody signed in", code["panel"], code["panel"] != 200),
    ("the password from the guide", code["password"], code["password"] != 200),
    ("the error page", code["error"], "DATABASE" not in text["error"] and ".py" not in text["error"]),
    ("anna and the invoice of boris", code["alien"], code["alien"] != 200),
    ("anna and her own invoice", code["own"], code["own"] == 200 or (code["own"] == 503 and not works)),
]
bad = 0
for name, number, good in CHECKS:
    bad += not good
    print("ok  " if good else "HOLE", number, name)
print("problems:", bad)
sys.exit(1 if bad else 0)
