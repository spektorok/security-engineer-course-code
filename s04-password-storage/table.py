"""One table of users stored in three ways, for lesson s04. People and passwords are made up.

    python3 table.py        # writes plain.txt, fast.txt and slow.txt and prints them"""
import hashlib

import slow

PEOPLE = {
    "anna": "sunflower7",
    "boris": "sunflower7",              # the same password as Anna, they do not know it
    "olga": "qwerty123",
    "gleb": "kolibri fonar 19 tihiy",
}

STORAGE = {
    "plain": lambda password: password,
    "fast": lambda password: hashlib.sha256(password.encode()).hexdigest(),   # quick and without a salt
    "slow": slow.make,
}

if __name__ == "__main__":
    for name, store in STORAGE.items():
        lines = [f"{user:6} {store(password)}" for user, password in PEOPLE.items()]
        with open(f"{name}.txt", "w") as file:
            file.write("\n".join(lines) + "\n")
        print(f"--- {name}.txt")
        print("\n".join(lines))
