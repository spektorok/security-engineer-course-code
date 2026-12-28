"""One action, two journals: work/bad.log and work/good.log. Compare the lines."""
import json
import pathlib

WORK = pathlib.Path(__file__).with_name("work")


def add(name, line):
    WORK.mkdir(exist_ok=True)
    with open(WORK / name, "a", encoding="utf-8") as file:
        file.write(line + "\n")


def bad(now, path, fields):
    """everything that came, as it came"""
    add("bad.log", f"{now:%H:%M} {path} " + " ".join(f"{k}={v}" for k, v in fields.items()))


def good(now, event, who, ip, result, **more):
    """when, what, who, from where, how it ended; the caller names every other field"""
    add("good.log", json.dumps({"time": now.isoformat(timespec="seconds"), "event": event, "who": who[:80], "from": ip, "result": result, **more}))
