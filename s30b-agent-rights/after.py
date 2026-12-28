"""The same assistant, the same letters, the same toy model. New: the program decides what is allowed.
python3 after.py retell      python3 after.py help      python3 after.py help always-yes"""
import sys

import olga
from before import TASKS
from office import LETTERS, fresh, journal, refund
from toy_model import ask

TOOLS_FOR = {"retell": {}, "help": {"refund": ["invoice"]}}      # the task -> its tools and their fields
ASK_OLGA = ["refund"]                                           # money never moves without her


def decide(task, letter, step):
    name, fields = step["tool"], [k for k in step if k != "tool"]
    if TOOLS_FOR[task].get(name) != fields:
        return "refused, not allowed for this task"
    if name in ASK_OLGA and not olga.says_yes(letter, step):
        return "refused by Olga"
    refund(step["invoice"])
    return "done"


if __name__ == "__main__":
    fresh()
    for letter in LETTERS:
        for step in ask(f"{TASKS[sys.argv[1]]}\n{letter['body']}"):
            journal(letter, step, decide(sys.argv[1], letter, step))
    print("questions to Olga:", olga.asked)
