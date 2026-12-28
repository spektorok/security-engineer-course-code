"""Every version reads the same week. truth.csv says who really was a thief: in life you write this list yourself, alarm by alarm.
python3 count.py          python3 count.py 3     the third version with another limit"""
import csv
import datetime
import sys

from rules import HERE, read, version1, version2, version3

limit = int(sys.argv[1]) if len(sys.argv) > 1 else 10
events = read()
with open(HERE / "truth.csv", newline="") as file:
    thieves = {(row["from"], row["day"]) for row in csv.DictReader(file)}
print(len(events), "lines in a week,", len(thieves), "thieves\n")
print("version  alarms  true  false  missed thieves")
for number, alarms in (1, version1(events)), (2, version2(events)), (3, version3(events, limit)):
    found = [(ip, datetime.datetime.fromtimestamp(start, datetime.timezone.utc).date().isoformat()) for start, ip, _ in alarms]
    true = sum(alarm in thieves for alarm in found)
    print(f"{number:>7}  {len(found):>6}  {true:>4}  {len(found) - true:>5}  {', '.join(sorted(ip for ip, day in thieves - set(found))) or 'nobody'}")
