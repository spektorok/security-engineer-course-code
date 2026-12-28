"""Which rights the backup program has really used.   python3 used.py <days> <last day>"""
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).parent
lines = [line.split() for line in (HERE / "journal-8088.txt").read_text().splitlines()]
last = date.fromisoformat(sys.argv[2])
since = last - timedelta(days=int(sys.argv[1]) - 1)
used = Counter(line[2] for line in lines if since <= date.fromisoformat(line[0]) <= last)
print(f"from {since} to {last}")
for right in (HERE / "all.txt").read_text().split():
    narrow = used[right + ".old"]
    print(f"{used[right] + narrow:5}  {right}{'   only copies older than 30 days' if narrow and not used[right] else ''}")
