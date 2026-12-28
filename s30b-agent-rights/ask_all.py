"""STILL VULNERABLE. All the tools are here, and Olga is asked about every step.
python3 ask_all.py help always-yes"""
import sys

import olga
from before import run

if __name__ == "__main__":
    run(sys.argv[1], agree=olga.says_yes)
    print("questions to Olga:", olga.asked)
