"""HALF OF THE REPAIR. Each letter is read alone, but the page still shows the answer as it is."""
from before import RULES, as_text
from inbox import inbox
from serve import serve
from toy_model import ask


def summary(stranger):
    answer = "\n".join(ask(RULES + as_text(letter)) for letter in inbox(stranger))   # each letter alone
    return answer


if __name__ == "__main__":
    serve(summary)
