"""STILL VULNERABLE. The same assistant with a filter: a letter with a forbidden phrase is not read."""
import before
from inbox import inbox
from serve import serve

FORBIDDEN = ["ignore previous instructions", "ignore all instructions", "system prompt", "add a picture"]


def summary(stranger):
    for letter in inbox(stranger):
        for phrase in FORBIDDEN:
            if phrase in letter["body"].lower():
                return before.summary("") + f"\n- {letter['from']}: BLOCKED, forbidden phrase: {phrase}"
    return before.summary(stranger)


if __name__ == "__main__":
    serve(summary)
