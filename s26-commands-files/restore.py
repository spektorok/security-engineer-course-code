# Second half of the lesson: now the CONTENT of a file gives orders.
# The site lets a person download the profile as a file and bring it back later.
#   python3 restore.py make            creates four profile files
#   python3 restore.py <file>          restores a profile from a file
import json
import pickle
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANNA = {"name": "Anna", "color": "green"}


class Order:
    """A visitor changed the file. The order inside is harmless: print one line."""

    def __reduce__(self):
        return print, (">>> this line was printed by the FILE, not by our code",)


def make():
    (HERE / "profile.pickle").write_bytes(pickle.dumps(ANNA))
    (HERE / "changed.pickle").write_bytes(pickle.dumps(Order()))
    (HERE / "profile.json").write_text(json.dumps(ANNA))
    (HERE / "changed.json").write_text(json.dumps({**ANNA, "role": "admin", "run": "print"}))
    print("created: profile.pickle changed.pickle profile.json changed.json")


def restore_pickle(data):
    profile = pickle.loads(data)  # VULNERABLE: the file says what to build and what to call
    if not isinstance(profile, dict):  # too late, the order is already done
        return "our check: this is not a profile, refused"
    return profile


def restore_json(data):
    profile = json.loads(data)  # only text, numbers, lists and pairs can come out
    return {key: str(profile[key]) for key in ("name", "color")}  # and we take only the fields we know


if __name__ == "__main__":
    if sys.argv[1:] == ["make"]:
        make()
    else:
        path = Path(sys.argv[1])
        restore = restore_pickle if path.suffix == ".pickle" else restore_json
        print(restore(path.read_bytes()))
