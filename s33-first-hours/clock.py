"""The 72 hours of the European rule start when you learned about it, not when the thief came in.
python3 clock.py 2027-01-22T23:45"""
import datetime
import sys

known = datetime.datetime.fromisoformat(sys.argv[1])
for hours in (24, 48, 72):
    print(f"{hours} h: {known + datetime.timedelta(hours=hours):%A %d.%m %H:%M}")
