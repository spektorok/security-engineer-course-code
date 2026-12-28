"""What the help desk can press.

  python3 desk.py lap-17 lost yes       report a laptop as lost (or: no)
  python3 desk.py lap-17 patched no     the laptop missed its updates
  python3 desk.py olga revoke           end all sessions of a person
"""
import json
import sys
from pathlib import Path

STATE = Path(__file__).parent / "state.json"
state = json.loads(STATE.read_text())
name, action, *value = sys.argv[1:]

if action == "revoke":
    before = len(state["sessions"])
    state["sessions"] = {c: who for c, who in state["sessions"].items() if who != name}
    print(f"{name}: {before - len(state['sessions'])} sessions ended")
elif action in ("lost", "patched", "encrypted"):
    state["devices"][name][action] = value[0] == "yes"
    print(f"{name}: {action} = {value[0]}")
else:
    sys.exit(__doc__)
STATE.write_text(json.dumps(state, indent=2) + "\n")
