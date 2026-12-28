"""The DNS journal: which machine asked for which name.
python3 names.py                      names that nobody asked for yesterday
python3 names.py cdn-check.example    who else asked for this name"""
import collections
import datetime
import json
import pathlib
import sys

lines = [json.loads(line) for line in (pathlib.Path(__file__).parent / "dns.log").read_text().splitlines()]
YESTERDAY, TODAY = "2027-01-18", "2027-01-19"

if len(sys.argv) > 1:
    first = {}
    count = collections.Counter()
    for line in lines:
        if line["asked"] == sys.argv[1]:
            first.setdefault(line["who"], line["time"][11:19])
            count[line["who"]] += 1
    for who, when in first.items():
        print(f"{who:<14} first at {when}, asked {count[who]} times")
else:
    known = {line["asked"] for line in lines if line["time"].startswith(YESTERDAY)}
    new = collections.defaultdict(list)
    for line in lines:
        if line["time"].startswith(TODAY) and line["asked"] not in known:
            new[line["asked"]].append(line)
    print(f"{len(lines)} lines, {len(new)} new names today")
    for name, asked in new.items():
        machine = [line for line in asked if line["who"] == asked[0]["who"]]
        times = [datetime.datetime.fromisoformat(line["time"]).timestamp() for line in machine]
        pause = f"every {round((times[-1] - times[0]) / (len(times) - 1) / 60)} min" if len(times) > 1 else "once"
        print(f"{name:<22} machines: {len({line['who'] for line in asked})}  asked: {len(asked):<4} {pause}")
