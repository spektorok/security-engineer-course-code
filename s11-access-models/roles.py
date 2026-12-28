"""How many roles it takes when a role is the only tool.   python3 roles.py | python3 roles.py old-building new-building"""
import itertools
import sys

parts = [("doctor", "nurse", "desk"), ("therapy", "surgery"), ("day", "night")] + ([sys.argv[1:]] if sys.argv[1:] else [])
names = ["-".join(one) for one in itertools.product(*parts)]
print("\n".join(names))
print(len(names), "roles")
