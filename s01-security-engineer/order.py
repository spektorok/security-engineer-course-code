"""Puts a list of findings in order for lesson s01.

    python3 order.py            # reads findings.csv
    python3 order.py my.csv     # your own list: finding,likelihood,impact,hours,why

likelihood and impact are 1 to 5. Risk here is one multiplied by the other.
It is a way to agree on an order, not a measurement: 20 is not "twice as dangerous" as 10."""
import csv
import sys

rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "findings.csv", newline="")))
for row in rows:
    row["risk"] = int(row["likelihood"]) * int(row["impact"])
rows.sort(key=lambda row: (-row["risk"], float(row["hours"])))   # big risk first, cheap fix first when equal

print(f"{'':3}{'risk':>4} {'hours':>6}  finding")
for place, row in enumerate(rows, 1):
    print(f"{place}. {row['risk']:>4} {row['hours']:>6}  {row['finding']}")
