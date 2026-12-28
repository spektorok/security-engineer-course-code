"""A teaching model of a new cloud account. It never talks to a real cloud.

  python3 cloud.py try          who can do what right now
  python3 cloud.py set 1 2      switch settings on (1-10)
  python3 cloud.py list         the ten settings, on or off
  python3 cloud.py reset        back to the first day

"need" must be yes, "bad" must be no.
"""
import json
import sys
from pathlib import Path

FILE = Path(__file__).parent / "cloud.json"

FIRST_DAY = {
    "owner second factor": "no", "owner keys": "1",
    "emergency account": "none",
    "people sign in with": "own passwords",
    "second factor": "for some",
    "admin rights": "always",
    "the program has": "a permanent key",
    "test and work": "together",
    "new permanent keys": "allowed",
    "the permanent log": "can be stopped",
    "unused rights": "kept",
}
SETTINGS = {
    1: {"owner second factor": "yes", "owner keys": "0"},
    2: {"emergency account": "ready"},
    3: {"people sign in with": "company sign-in"},
    4: {"second factor": "for everyone"},
    5: {"admin rights": "for one hour"},
    6: {"the program has": "a role"},
    7: {"test and work": "apart"},
    8: {"new permanent keys": "banned from above"},
    9: {"the permanent log": "protected from above"},
    10: {"unused rights": "removed"},
}

# who tries what, which line of the cloud decides, which value lets them in
ATTEMPTS = [
    ("need", "denis signs in and opens the invoices", None, None),
    ("need", "the program saves a new invoice", None, None),
    ("bad", "stranger with the owner's password", "owner second factor", "no"),
    ("bad", "stranger with the owner's old key", "owner keys", "1"),
    ("bad", "igor, left in spring, old password", "people sign in with", "own passwords"),
    ("bad", "stranger guessed a test password", "second factor", "for some"),
    ("bad", "stolen session of denis, at night, delete", "admin rights", "always"),
    ("bad", "stranger with the program's key from Git", "the program has", "a permanent key"),
    ("bad", "test program reads real invoices", "test and work", "together"),
    ("bad", "one more permanent key, just for today", "new permanent keys", "allowed"),
    ("bad", "admin stops the permanent log", "the permanent log", "can be stopped"),
    ("bad", "the program deletes invoices (never did)", "unused rights", "kept"),
]


def company_sign_in_is_down(cloud):
    if cloud["people sign in with"] == "own passwords":
        return True, "people sign in with: own passwords"
    return cloud["emergency account"] == "ready", f"emergency account: {cloud['emergency account']}"


def try_all(cloud):
    ok, why = company_sign_in_is_down(cloud)
    rows = [("need", "company sign-in is down, we still get in", ok, why)]
    for want, text, line, lets_in in ATTEMPTS:
        if line is None:
            rows.append((want, text, True, ""))
        else:
            rows.append((want, text, cloud[line] == lets_in, f"{line}: {cloud[line]}"))
    wrong = 0
    for want, text, ok, why in rows:
        good = ok == (want == "need")
        wrong += not good
        mark = "  " if good else "<-"
        print(f"{want:<5}{text:<43}{'yes' if ok else 'no':<4}{mark} {why}".rstrip())
    print(f"wrong answers: {wrong}")
    return wrong


if __name__ == "__main__":
    action, *rest = sys.argv[1:] or ["help"]
    cloud = json.loads(FILE.read_text()) if FILE.exists() else dict(FIRST_DAY)
    if action == "try":
        sys.exit(1 if try_all(cloud) else 0)
    elif action == "set":
        for number in map(int, rest):
            cloud.update(SETTINGS[number])
            print(f"{number}: " + ", ".join(f"{k} = {v}" for k, v in SETTINGS[number].items()))
    elif action == "list":
        for number, change in SETTINGS.items():
            done = all(cloud[k] == v for k, v in change.items())
            print(f"{'on ' if done else 'off'} {number:>2}  " + ", ".join(f"{k}: {cloud[k]}" for k in change))
    elif action == "reset":
        cloud = dict(FIRST_DAY)
    else:
        sys.exit(__doc__)
    FILE.write_text(json.dumps(cloud, indent=2) + "\n")
