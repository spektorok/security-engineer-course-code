"""Four questions about every finding, then the table gives the deadline.
python3 order.py
python3 order.py HOLE-125     the same, but HOLE-125 is in KEV since this morning
python3 order.py www vpn      the same, but these servers are closed from the internet"""
import sys

from holes import ORDER, by_questions, findings, show

words = sys.argv[1:]
rows = by_questions(findings([w for w in words if w.startswith("HOLE-")], [w for w in words if not w.startswith("HOLE-")]))
for deadline in ORDER:
    print(f"{sum(row['deadline'] == deadline for row in rows):>4}  {deadline}")
print()
show(rows[:10])
