"""Which copy do we take? Every copy was restored on an empty server and every invoice was opened.
python3 restore.py            all copies
python3 restore.py --pick     the newest copy where every invoice opens"""
import csv
import datetime
import pathlib
import sys

SPOILED = datetime.datetime(2027, 1, 19, 14, 50)
with open(pathlib.Path(__file__).parent / "copies.csv", newline="") as file:
    copies = list(csv.DictReader(file))
for copy in copies:
    print(f"{copy['made']}  invoices {copy['invoices']}, opened {copy['opened']}")
if "--pick" in sys.argv:
    good = [copy for copy in copies if copy["opened"] == copy["invoices"]][-1]
    lost = SPOILED - datetime.datetime.fromisoformat(good["made"])
    print(f"\ntake {good['made']}, work to enter again: {lost.seconds // 3600} h {lost.seconds // 60 % 60} min")
