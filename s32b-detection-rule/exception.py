"""Denis tests the login page every week and wakes up the person on duty. Two ways to make an exception.
python3 exception.py"""
import datetime

from rules import names, read, version3

OFFICE = "198.51.100.10"
UNTIL = "2027-01-31"


def by_address(event):
    return event["from"] == OFFICE


def by_name(event):
    return event["from"] == OFFICE and event["who"].startswith("test-") and event["time"][:10] <= UNTIL


for title, skip in ("no exception", lambda event: False), ("the whole office address", by_address), (f"only names test-, until {UNTIL}", by_name):
    alarms = version3([event for event in read("tuesday.log") if not skip(event)])
    print(f"{title}: {len(alarms)} alarms")
    for start, ip, box in alarms:
        who = sorted(names(box, "wrong password"))
        print(f"   {datetime.datetime.fromtimestamp(start, datetime.timezone.utc):%a %d.%m %H:%M}  from {ip}: {len(who)} names, {who[0]}, {who[1]} ...")
