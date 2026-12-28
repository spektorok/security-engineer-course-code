"""Nothing is changed here. The program only reads the list of rights and answers: whose hands can spoil what?
python3 reach.py olga      python3 reach.py denis"""
import json
import pathlib
import sys

plans = json.loads((pathlib.Path(__file__).parent / "places.json").read_text())
who = sys.argv[1]
for plan, places in plans.items():
    print(f"\n{plan}")
    for place, may_change in places.items():
        print(f"   {'LOST' if who in may_change else 'safe'}  {place}")
