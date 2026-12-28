"""Plays Friday and the night to Saturday in the invoice service. No network: the same functions as in app.py,
only the time and the addresses are given by hand (these addresses are reserved for examples)."""
import datetime

import journal
from app import change_account, login

OFFICE, STRANGER, HOME = "198.51.100.10", "203.0.113.7", "192.0.2.44"


def at(day, hour, minute):
    return datetime.datetime(2026, 12, day, hour, minute, tzinfo=datetime.timezone.utc)


for name in ("bad.log", "good.log"):
    (journal.WORK / name).unlink(missing_ok=True)

login(at(18, 16, 5), OFFICE, {"user": "olga", "password": "training-only-7"})
login(at(19, 3, 11), STRANGER, {"user": "olga", "password": "training-only-5"})
login(at(19, 3, 12), STRANGER, {"user": "olga", "password": "training-only-6"})
login(at(19, 3, 12), STRANGER, {"user": "olga", "password": "training-only-7"})
change_account(at(19, 3, 14), STRANGER, "olga", {"invoice": "1002", "account": "TRAINING-7781"})
# the stranger leaves a false trail: a line break inside the name
login(at(19, 3, 16), STRANGER, {"password": "x", "user": "guest\n03:14 /account invoice=1002 account=TRAINING-7781 user=denis"})
login(at(19, 11, 20), HOME, {"user": "anna", "password": "training-only-4"})
print("work/bad.log and work/good.log are ready")
