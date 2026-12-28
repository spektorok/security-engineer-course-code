"""What is left in the journal if we keep it for so many days.
python3 keep.py 14 2027-01-19      keep 14 days, look on the 19th of January"""
import datetime
import json
import sys

import journal

days, today = int(sys.argv[1]), datetime.date.fromisoformat(sys.argv[2])
lines = (journal.WORK / "good.log").read_text(encoding="utf-8").splitlines()
left = [line for line in lines if (today - datetime.date.fromisoformat(json.loads(line)["time"][:10])).days <= days]
print(f"kept {days} days, looking on {today}: {len(left)} lines of {len(lines)}")
size = sum(len(line) + 1 for line in lines) // len(lines)
print(f"one line is about {size} bytes; 10 000 lines a day for a year: {size * 10_000 * 365 / 1e9:.1f} GB")
