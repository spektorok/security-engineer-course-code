"""The repair of one day, in the system and not on paper.
python3 fix.py              three repairs
python3 fix.py exception    three repairs and one written exception
python3 fix.py back         as at the start"""
import sys

from system import TODAY, WORK, fresh


def change(name, old, new):
    path = WORK / name
    path.write_text(path.read_text().replace(old, new))


def add(name, line):
    with open(WORK / name, "a") as file:
        file.write(line + "\n")


fresh()
if "back" in sys.argv:
    print("work/ is as at the start")
else:
    change("accounts.csv", "igor,yes,,", f"igor,no,{TODAY},")
    change("accounts.csv", "olga,yes,,no", "olga,yes,,yes")
    add("backup.log", f"{TODAY} restore ok 1219 invoices 14 min")
    print("work/ is repaired")
    if "exception" in sys.argv:
        add("exceptions.csv", "8,old-reports,the old program cannot do it,denis,2027-02-01,only from the office and only reading")
        print("one exception is written")
