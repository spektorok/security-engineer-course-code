"""Opens a token: python3 look.py anna.token. No key is needed, anybody can do it."""
import json
import sys
import time

sys.dont_write_bytecode = True
from tokens import unb64

head, claims, signature = open(sys.argv[1]).read().split(".")
print("1. how it is signed:", json.dumps(json.loads(unb64(head))))
print("2. what it says:    ", json.dumps(json.loads(unb64(claims)), indent=2).replace("\n", "\n    "))
print("   good until:       ", time.strftime("%d.%m.%Y %H:%M", time.localtime(json.loads(unb64(claims))["exp"])))
print("3. signature:       ", signature[:40] + "...", len(unb64(signature)), "bytes")
