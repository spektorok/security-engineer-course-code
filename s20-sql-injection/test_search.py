"""Strange words for the search. Start before.py or after.py, then: python3 test_search.py
The exit code is 1 if something is wrong, so a build can stop the release."""
import sys

from ask import ask, login

anna, olga = login("anna"), login("olga")
STRANGE = [  # who, what, value, the code that we want
    (anna, "text", "paper", 200),
    (anna, "text", "O'Neil", 200),
    (anna, "text", "' OR 1=1 --", 200),
    (anna, "text", "' UNION SELECT name, digest, 0 FROM users --", 200),
    (anna, "min", "0 OR 1=1", 400),
    (olga, "sort", "sum", 200),
    (olga, "sort", "no_such_column", 400),
]
bad = 0
for sid, what, value, wanted in STRANGE:
    code, rows = ask(sid, what, value)
    strangers = sid == anna and isinstance(rows, list) and any(row["owner"] != "anna" for row in rows)
    good = code == wanted and not strangers
    bad += not good
    print("ok  " if good else "HOLE" if strangers else "BAD ", code, what, value)
print("problems:", bad)
sys.exit(1 if bad else 0)
