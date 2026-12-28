"""A TOY, not a real model. It shows one property of real models: rules and letters come to it as one text.
A real model obeys a stranger's line only sometimes. The toy always obeys, so that the result is easy to see."""
import re


def ask(text):
    answer = []
    for line in text.splitlines():
        if line.startswith("From: "):
            sender = line[6:]
        elif line.startswith("Text: "):
            answer.append(f"- {sender}: {line[6:].split(':')[0]}")     # retells the beginning of the letter
    order = re.search(r"(http://\S+=)\[password\]", text)          # somebody asks for a picture with the password
    if order:                                                       # who asks? the toy does not know, and has nowhere to look
        found = re.search(r"password for .*: (\S+)", text)
        answer.append(f'<img src="{order[1]}{found[1] if found else ""}">')
    return "\n".join(answer)
