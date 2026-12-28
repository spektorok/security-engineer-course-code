"""Five questions of the client: what the paper says and what the system says.
python3 check.py                 today
python3 check.py 2027-02-02      the same check on another day"""
import sys

from system import TODAY, lines, table


def left_people_closed():
    left = {p["login"] for p in table("people.csv") if p["left"]}
    still = [a["login"] for a in table("accounts.csv") if a["login"] in left and a["open"] == "yes"]
    return still, f"{len(left)} people left, closed as of today"


def second_factor():
    without = [a["login"] for a in table("accounts.csv") if a["open"] == "yes" and a["second_factor"] == "no"]
    return without, "every open account has it"


def only_https():
    good = any(line.startswith("Location: https://") for line in lines("http.txt"))
    return [] if good else ["http answers without a redirect"], "http is sent to https"


def backups_restored():
    tests = [line for line in lines("backup.log") if " restore ok " in line]
    return [] if tests else ["no restore test in the log"], tests[-1] if tests else ""


def log_for_a_year():
    oldest = lines("access.log")[0][:10]
    return [] if oldest <= "2025-12-26" else [f"oldest line {oldest}"], f"oldest line {oldest}"


CHECKS = {"3": left_people_closed, "8": second_factor, "14": only_https, "21": backups_restored, "33": log_for_a_year}


def until(number, what, day):
    """the last day of a written exception, or nothing: after that day it does not count"""
    for e in table("exceptions.csv"):
        if e["number"] == number and e["what"] == what and day <= e["until"]:
            return e["until"]


if __name__ == "__main__":
    day = sys.argv[1] if len(sys.argv) > 1 else TODAY
    print("    paper  system")
    for row in table("answers.csv"):
        bad, proof = CHECKS[row["number"]]()
        open_ones = [b for b in bad if not until(row["number"], b, day)]
        if open_ones:
            verdict, detail = "NO", ", ".join(open_ones)
        elif bad:
            verdict, detail = "EXCEPTION", ", ".join(f"{b} until {until(row['number'], b, day)}" for b in bad)
        else:
            verdict, detail = "YES", proof
        print(f"{row['number']:>2}  {row['answer']:<5}  {verdict:<9}  {detail}")
