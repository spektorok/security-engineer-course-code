"""The new pipeline: four checks, then a person, and only then the key.
  python3 pipeline_after.py pr/1.py
  python3 pipeline_after.py pr/5.py --approved-by colleague"""
import ast
import os
import re
import sys

from tools import HERE, ask, start

AUTHOR = "author"


def secrets(path):
    for number, line in enumerate((HERE / path).read_text().splitlines(), 1):
        if re.search(r"(demo_key_|AKIA|-----BEGIN)\w+", line):
            return f"line {number}: a key is written in the code"


def sast(path):
    """Reads the code, does not run it."""
    for node in ast.walk(ast.parse((HERE / path).read_text())):
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "execute":
            if isinstance(node.args[0], (ast.JoinedStr, ast.BinOp)):
                return f"line {node.lineno}: SQL is glued together with somebody's text"


def two_people(path):
    """Knows who owns what. The first two checks do not."""
    if "1001" not in ask("anna", "/search?text=hosting")[1]:
        return "anna cannot find her own invoice"
    if "1002" in ask("anna", "/search?text=hosting")[1]:
        return "anna found invoice 1002, it belongs to boris"


def dast(path):
    """Knocks at the running service with strange input, does not see the code."""
    for strange in ("/search?text='", "/search?limit=abc", "/search?limit=-1", "/search?text=%00"):
        code, text = ask("anna", strange)
        if code >= 500 or "Traceback" in text:
            return f"GET {strange} gives {code} and shows our code to a stranger"


def step(name, check, path):
    problem = check(path)
    print(f"{'STOP' if problem else 'ok':<7}{name:<12}{problem or ''}".rstrip(), flush=True)
    return not problem


def checks(path):
    if not (step("secrets", secrets, path) and step("sast", sast, path)):
        return False
    # the code of the pull request runs here, so no key is given to it
    clean = {name: value for name, value in os.environ.items() if name in ("PATH", "SYSTEMROOT", "LANG")}
    server = start(path, clean)
    try:
        return step("two people", two_people, path) and step("dast", dast, path)
    finally:
        server.terminate()


if __name__ == "__main__":
    path = sys.argv[1]
    person = sys.argv[3] if sys.argv[2:3] == ["--approved-by"] else None
    if not checks(path):
        sys.exit(1)
    if person is None or person == AUTHOR:
        print("WAIT   review      " + ("the author cannot approve own work" if person else "a colleague has to read it"))
        sys.exit(1)
    print(f"ok     review      approved by {person}")
    print("RELEASED   the key was given only to this last step")
