"""Who may open what, asked from the running program.   python3 table.py [port]"""
import sys
import urllib.error
import urllib.request

port = sys.argv[1] if len(sys.argv) > 1 else "8085"
print(f"{'':20} card  visit  invoice   of Anna")
for name, job in (("vera", "doctor"), ("rita", "front desk"), ("olga", "accountant")):
    codes = []
    for what in ("card", "visit", "invoice"):
        ask = urllib.request.Request(f"http://127.0.0.1:{port}/anna/{what}", headers={"Cookie": f"session=demo-{name}"})
        try:
            codes.append(urllib.request.urlopen(ask).status)
        except urllib.error.HTTPError as answer:
            codes.append(answer.code)
    print(f"{name:6}{job:14} {codes[0]}   {codes[1]}    {codes[2]}")
