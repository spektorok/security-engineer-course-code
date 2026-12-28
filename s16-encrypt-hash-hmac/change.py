"""Changes a few bytes of a closed file without opening it.

  python3 change.py invoice.enc 61 0120 9120

Whoever knows what is written at that place (every invoice looks the same)
can replace it with something else. No key is used here.
"""
import sys
from pathlib import Path

name, place, old, new = sys.argv[1:5]
if len(old) != len(new):
    sys.exit("old and new must be of the same length")
path = Path(name)
data = bytearray(path.read_bytes())
start = int(place) % len(data)
for i, (a, b) in enumerate(zip(old.encode(), new.encode())):
    data[start + i] ^= a ^ b
path.write_bytes(data)
print(f"{name}: {len(new)} bytes changed, the key was not needed")
