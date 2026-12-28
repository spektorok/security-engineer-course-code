"""Moving an old table to the slow hash without asking people for new passwords, lesson s04.

    python3 signin.py wrap                   # today: put every old hash inside the slow one
    python3 signin.py anna sunflower7        # next sign-in: the line becomes a clean Argon2id
    python3 signin.py new client qwerty123   # sign-up: a password from the common list is refused

The table is users.txt. If there is none, it starts as a copy of fast.txt (SHA-256, no salt)."""
import hashlib
import secrets
import sys
from pathlib import Path

import slow

COMMON = {"123456", "password", "qwerty", "qwerty123", "111111", "sunflower7"}   # a real list has millions of lines
TABLE = Path("users.txt")
if not TABLE.exists():
    TABLE.write_text(Path("fast.txt").read_text())
users = dict(line.split(maxsplit=1) for line in TABLE.read_text().splitlines())


def sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()


def kind(line):
    return "wrapped" if line.startswith("wrapped") else "slow" if line.startswith("$") else "old fast hash"


def save():
    TABLE.write_text("".join(f"{user:6} {line}\n" for user, line in users.items()))


def sign_in(user, password):
    line = users.get(user)
    if line is None:
        slow.make(password)                  # do the same slow work, so the time does not tell which names exist
        return False
    if kind(line) == "wrapped":              # slow(sha256(password))
        right = slow.check(sha256(password), line.removeprefix("wrapped"))
    elif kind(line) == "slow":
        right = slow.check(password, line)
    else:
        right = secrets.compare_digest(sha256(password), line)
    if right and kind(line) != "slow":       # the only moment when we know the password: use it
        users[user] = slow.make(password)
        save()
    return right


args = sys.argv[1:]
if args == ["wrap"]:
    for user, line in users.items():
        if kind(line) == "old fast hash":
            users[user] = "wrapped" + slow.make(line)
    save()
    for user, line in users.items():
        print(f"{user:6} {line[:60]}...")
elif len(args) == 3 and args[0] == "new":
    _, user, password = args
    if password in COMMON:
        print("this password is in the list of common ones, pick another")
    elif len(password) < 15:
        print("too short: 15 characters or more, a few words will do")
    else:
        users[user] = slow.make(password)
        save()
        print("saved")
elif len(args) == 2:
    user, password = args
    before = kind(users.get(user, ""))
    ok = sign_in(user, password)
    print(f"{'welcome' if ok else 'wrong name or password'}" + (f", line in the table: {before} -> {kind(users[user])}" if ok else ""))
else:
    print(__doc__)
