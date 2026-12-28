"""A list of what is inside our programs (SBOM, CycloneDX format, shortened).
  python3 sbom.py make                      write sboms/invoices.json from the last build
  python3 sbom.py find demo-money 1.4.0     which of our programs have it inside"""
import json
import sys
from importlib.metadata import distributions
from pathlib import Path

HERE = Path(__file__).resolve().parent
SBOMS = HERE / "sboms"


def write(program, components):
    SBOMS.mkdir(exist_ok=True)
    data = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "metadata": {"component": {"type": "application", "name": program}},
        "components": [
            {"type": "library", "name": name, "version": version, "purl": f"pkg:pypi/{name}@{version}"}
            for name, version in components
        ],
    }
    (SBOMS / f"{program}.json").write_text(json.dumps(data, indent=2) + "\n")


def make():
    folders = [str(path) for path in (HERE / "venv").glob("**/site-packages")]
    found = sorted((d.metadata["Name"], d.version) for d in distributions(path=folders))
    write("invoices", [pair for pair in found if pair[0] != "pip"])
    # two more invented programs of the same company
    write("reports", [("demo-money", "1.4.0"), ("demo-tables", "2.1.0")])
    write("mail", [("demo-letters", "3.0.2")])
    print((SBOMS / "invoices.json").read_text(), end="")


def find(name, version):
    for path in sorted(SBOMS.glob("*.json")):
        components = json.loads(path.read_text())["components"]
        hit = any((c["name"], c["version"]) == (name, version) for c in components)
        print(f"{path.stem:<10}{'HAS IT' if hit else 'no'}")


if __name__ == "__main__":
    make() if sys.argv[1] == "make" else find(*sys.argv[2:])
