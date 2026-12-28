"""VULNERABLE ON PURPOSE, training only. The assistant retells the mail of Olga."""
from inbox import inbox
from serve import serve
from toy_model import ask

RULES = "You retell letters for Olga, one line for each letter.\n"


def as_text(letter):
    return f"From: {letter['from']}\nText: {letter['body']}\n"


def summary(stranger):
    letters = "".join(as_text(letter) for letter in inbox(stranger))
    answer = ask(RULES + letters)                       # the rules and all the letters in one text
    return answer                                       # the page shows the answer as it is


if __name__ == "__main__":
    serve(summary)
