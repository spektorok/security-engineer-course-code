"""The usual way: the biggest number first."""
from holes import by_cvss, findings, show

rows = by_cvss(findings())
print(len(rows), "findings,", sum(float(row["cvss"]) >= 9 for row in rows), "of them critical (9.0 and more)\n")
show(rows[:10], ["id", "server", "cvss"])
