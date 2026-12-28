"""Friday night, 23:40. Four decisions and the price of each one. Nothing is switched off here: the program only counts.
python3 decide.py wait | stop | password | cut          python3 decide.py cut 23:55     the same decision at another minute"""
import datetime
import sys

CLIENTS, PER_MINUTE = 1214, 8
at = lambda text: datetime.datetime.fromisoformat(f"2027-01-{'22' if text >= '12' else '23'}T{text}")
EXPORT, MORNING = at("23:31"), at("08:00")
MINUTE = {"wait": "08:00", "stop": "23:45", "password": "23:45", "cut": "00:10"}


def taken(until):
    """how many clients left by this minute"""
    return min(CLIENTS, int((until - EXPORT).total_seconds() // 60) * PER_MINUTE)


what = sys.argv[1]
minute = at(sys.argv[2] if len(sys.argv) > 2 else MINUTE[what])
answers = {
    # decision: (minute when the export really stops, minutes without the service, what is left of the traces, who can come back)
    "wait": (MORNING, 0, "kept", "denis (stolen session), support2"),
    "stop": (minute, int((MORNING - minute).total_seconds() // 60), "memory is gone", "support2, when the service is up again"),
    "password": (MORNING, 0, "kept", "denis (stolen session), support2"),
    "cut": (minute, 0, "kept", "nobody we know of"),
}
stopped, down, traces, back = answers[what]
print(f"decision: {what} at {minute:%H:%M}")
print(f"   clients taken:      {taken(stopped)} of {CLIENTS}")
print(f"   service was down:   {down // 60} h {down % 60} min")
print(f"   traces:             {traces}")
print(f"   who can come back:  {back}")
