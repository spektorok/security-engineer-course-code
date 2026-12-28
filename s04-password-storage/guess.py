"""How much work a stolen table asks for, lesson s04. Works only with the made-up tables from table.py and signin.py.

    python3 guess.py fast.txt       # plain SHA-256, no salt
    python3 guess.py users.txt      # the same people after "signin.py wrap"
    python3 guess.py slow.txt       # Argon2id from the start

The list has twelve words. Real lists have many millions, the arithmetic is the same."""
import hashlib
import sys
import time

import slow

WORDS = ["123456", "password", "qwerty", "qwerty123", "111111", "dragon", "iloveyou", "football", "monkey",
         "sunflower", "sunflower7", "letmein"]


def sha256(word):
    return hashlib.sha256(word.encode()).hexdigest()


def fits(word, line):
    if line.startswith("wrapped"):                        # slow(sha256(password)), see signin.py
        return slow.check(sha256(word), line[len("wrapped"):])
    return slow.check(word, line)


if len(sys.argv) != 2:
    sys.exit(__doc__)
table = dict(line.split(maxsplit=1) for line in open(sys.argv[1]).read().splitlines())
found, tries = {}, 0
start = time.perf_counter()

if not any("$" in line for line in table.values()):
    # no salt: count each word once and look it up in the whole table
    ready = {}
    for word in WORDS:
        ready[sha256(word)] = word
        tries += 1
    found = {user: ready[line] for user, line in table.items() if line in ready}
else:
    # everyone has a different salt: every word has to be counted again for every person
    for user, line in table.items():
        for word in WORDS:
            tries += 1
            if fits(word, line):
                found[user] = word
                break

spent = time.perf_counter() - start
for user in table:
    print(f"{user:6} {found.get(user, '-')}")
print(f"hashes: {tries}, time: {spent:.6f} s, one hash: {spent / tries * 1000:.4f} ms")
