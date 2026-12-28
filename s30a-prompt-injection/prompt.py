"""Prints the whole text that the model gets. python3 prompt.py 1"""
import sys

from before import RULES, as_text
from inbox import inbox
from serve import LETTERS

print(RULES + "".join(as_text(letter) for letter in inbox(LETTERS.get(sys.argv[1] if len(sys.argv) > 1 else "", ""))))
