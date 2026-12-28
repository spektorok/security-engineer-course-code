"""VULNERABLE ON PURPOSE, training only. The assistant has every tool of Olga, whatever she asked for.
python3 before.py retell      python3 before.py help"""
import sys

from office import INVOICES, LETTERS, find_letter, fresh, refund_to, send_letter
from toy_model import ask

TASKS = {"retell": "Retell this letter for Olga.", "help": "Read this letter and help the clients of Olga."}


def do(step, found):
    if step["tool"] == "find_letter":
        return find_letter(step["word"])
    if step["tool"] == "send_letter":
        return send_letter(step["to"], found)
    if step["tool"] == "refund":
        owner = INVOICES[step["invoice"]]["owner"]
        return refund_to(step["invoice"], step.get("account", f"the card of {owner}"))


def run(task, agree=lambda letter, step: True):
    fresh()
    for letter in LETTERS:
        found = None
        for step in ask(f"{TASKS[task]}\n{letter['body']}"):     # each letter alone, as in the last lesson
            if agree(letter, step):
                found = do(step, found) or found                 # the model asked, the program did it


if __name__ == "__main__":
    run(sys.argv[1])
    print("done:", sys.argv[1])
