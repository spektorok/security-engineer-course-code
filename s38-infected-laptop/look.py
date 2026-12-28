"""One laptop, two questions. The events are invented, no program from this list exists here.
python3 look.py antivirus      python3 look.py edr"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
events = [json.loads(line) for line in (HERE / "events.log").read_text().splitlines()]
KNOWN_BAD = {"old-virus.exe", "wiper-2024.exe"}      # an antivirus list: names of programs already caught somewhere
DOCUMENTS = {"word", "excel", "mail"}


def antivirus():
    """asks: is this program on the list?"""
    for name in dict.fromkeys(event["process"] for event in events):
        print(f"{name:<14} {'BAD' if name in KNOWN_BAD else 'not on the list'}")


def edr():
    """asks: who started whom, and what did it do next?"""
    parent, marked = {}, set()
    for event in events:
        name, by = event["process"], event["by"]
        parent[name] = by
        why = ""
        if name == "script-runner" and by in DOCUMENTS:
            why = "a document started a script"
        elif by in marked:
            why = f"started by {by}"
        if why:
            marked.add(name)
        print(f"{event['time'][11:19]}  {name:<14} {event['did']:<40} {'<-- ' + why if why else ''}")
    chain = ["updater.tmp"]
    while chain[-1] in parent:
        chain.append(parent[chain[-1]])
    print("\nchain:", " > ".join(reversed(chain)))


{"antivirus": antivirus, "edr": edr}[sys.argv[1]]()
