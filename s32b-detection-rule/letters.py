"""The alerts that the person on duty gets.      python3 letters.py 1      python3 letters.py 3"""
import collections
import datetime
import sys

import rules

alarms = getattr(rules, "version" + sys.argv[1])(rules.read())
for start, ip, box in alarms:
    when = datetime.datetime.fromtimestamp(start, datetime.timezone.utc)
    bad, inside = rules.names(box, "wrong password"), rules.names(box, "ok")
    print(f"ALARM {when:%a %d.%m %H:%M}  from {ip}: {rules.wrong(box)} wrong passwords, names: {len(bad)}, got in: {len(inside)}")
    if sys.argv[1] == "3":
        print("   got in:", ", ".join(sorted(inside)) or "nobody")
print("\nalerts by address:")
for ip, count in collections.Counter(ip for _, ip, _ in alarms).most_common():
    print(f"{count:>4}  {ip}")
