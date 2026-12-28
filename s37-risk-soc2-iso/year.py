"""The look of an auditor: not today, but the whole year. Who left and how many days the account stayed open."""
import datetime

from system import TODAY, table

day = datetime.date.fromisoformat
accounts = {a["login"]: a for a in table("accounts.csv")}
for person in table("people.csv"):
    if person["left"]:
        closed = accounts[person["login"]]["closed_on"]
        days = (day(closed or TODAY) - day(person["left"])).days
        print(f"{person['login']:<6} left {person['left']}   closed {closed or 'still open':<11} {days:>3} days   {'ok' if closed and days <= 1 else 'LATE'}")
