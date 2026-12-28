"""The old pipeline: one check, and the release key is open to everybody.
  python3 pipeline_before.py pr/1.py"""
import os
import sys

from tools import ask, start

DEPLOY_KEY = "training-only-not-real"

server = start(sys.argv[1], {**os.environ, "DEPLOY_KEY": DEPLOY_KEY})  # mistake: the key is in the room
code, text = ask("anna", "/search?text=hosting")
server.terminate()
if code != 200 or "1001" not in text:
    sys.exit("STOP   search does not work")
print("ok     anna finds her invoice")
print("RELEASED")
