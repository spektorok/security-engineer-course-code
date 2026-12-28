"""300 made-up findings of a scanner. The numbers HOLE-001... are not real CVE numbers.
table.csv is the table of the CISA directive BOD 26-04 (June 2026) in our words."""
import csv
import pathlib

HERE = pathlib.Path(__file__).parent


def read(name):
    with open(HERE / name, newline="") as file:
        return list(csv.DictReader(file))


PUBLIC = {row["server"]: row["public"] for row in read("servers.csv")}
FOUR = ["public", "kev", "automatable", "impact"]
DEADLINE = {tuple(row[q] for q in FOUR): row["deadline"] for row in read("table.csv")}
ORDER = list(dict.fromkeys(DEADLINE.values()))        # 3 days + look inside, 3 days, 14 days, 60 days, next big update


def findings(now_in_kev=(), closed=()):
    rows = read("findings.csv")
    for row in rows:
        row["public"] = "no" if row["server"] in closed else PUBLIC[row["server"]]
        if row["id"] in now_in_kev:
            row["kev"] = "yes"
        row["deadline"] = DEADLINE[tuple(row[q] for q in FOUR)]
    return rows


def by_cvss(rows):
    return sorted(rows, key=lambda row: -float(row["cvss"]))


def by_questions(rows):
    return sorted(rows, key=lambda row: (ORDER.index(row["deadline"]), -float(row["epss"])))


NAMES = ["id", "server", "cvss", "epss", "public", "kev", "automatable", "impact", "deadline"]


def show(rows, names=NAMES):
    print("".join(f"{n:<{max(len(n), 9) + 2}}" for n in names))
    for row in rows:
        print("".join(f"{row[n]:<{max(len(n), 9) + 2}}" for n in names).rstrip())
