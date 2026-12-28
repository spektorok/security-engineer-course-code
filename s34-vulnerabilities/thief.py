"""A thief in our toy world: walks from the internet and tries only what is already used in real attacks.
python3 thief.py            nothing is repaired
python3 thief.py cvss       the ten biggest numbers are repaired
python3 thief.py questions  the ten from the four questions are repaired"""
import sys

from holes import by_cvss, by_questions, findings

rows = findings()
way = sys.argv[1] if len(sys.argv) > 1 else ""
repaired = {row["id"] for row in {"cvss": by_cvss, "questions": by_questions}.get(way, lambda _: [])(rows)[:10]}
doors = [row for row in rows if row["public"] == "yes" and row["kev"] == "yes" and row["id"] not in repaired]
for row in doors:
    print(f"got in: {row['id']} on {row['server']}, cvss {row['cvss']}")
print("repaired:", len(repaired), "  open doors:", len(doors))
