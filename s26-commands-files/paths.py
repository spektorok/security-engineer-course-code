# When you must accept a name from outside: a popular fix that fails and one that works.
# Nothing is opened here, the script only prints where each name would lead.
import os.path
from pathlib import Path

BASE = Path("/srv/up")
NAMES = ["cat.png", "../demo-secret.txt", "....//demo-secret.txt", "/etc/hosts", "../up-old/cat.png"]


def naive(name):
    return os.path.normpath(os.path.join(BASE, name.replace("../", "")))


def starts_with(name):
    path = os.path.normpath(os.path.join(BASE, name))
    return path if path.startswith(str(BASE)) else "REFUSED"


def correct(name):
    path = (BASE / name).resolve()
    return str(path) if path.is_relative_to(BASE.resolve()) else "REFUSED"


print(f"{'name from the browser':<26}{'remove ../':<26}{'startswith':<31}{'resolve + is_relative_to'}")
for name in NAMES:
    print(f"{name:<26}{naive(name):<26}{starts_with(name):<31}{correct(name)}")
