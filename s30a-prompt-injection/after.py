"""The same assistant and the same toy model. Two lines are different."""
import html

from before import RULES, as_text
from inbox import inbox
from serve import serve
from toy_model import ask


def summary(stranger):
    answer = "\n".join(ask(RULES + as_text(letter)) for letter in inbox(stranger))   # each letter alone
    return html.escape(answer)                          # the page shows the answer as plain text


if __name__ == "__main__":
    serve(summary)
