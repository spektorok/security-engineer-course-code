"""The question to Olga. With the word always-yes she is tired: she answers yes to everything without reading."""
import sys

asked = 0


def says_yes(letter, step):
    global asked
    asked += 1
    print(f"QUESTION {asked}. The letter of {letter['from']} asks for:")
    print("   ", " ".join(f"{k}={v}" for k, v in step.items()))
    if "always-yes" in sys.argv:
        print("    yes")
        return True
    return input("    yes or no: ").strip() == "yes"
