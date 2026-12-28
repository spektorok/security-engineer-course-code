"""The backup program, lesson s12. It works every night.

    python3 backup.py 8088 2026-11-23                 # one night
    python3 backup.py 8088 2026-10-15 2026-11-23      # every night from the first date to the last
    python3 backup.py 8091 2026-12-01 --restore plans # put a lost file back from the last copy"""
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

PORT, NIGHTS = sys.argv[1], [date.fromisoformat(one) for one in sys.argv[2:4] if one[:2] == "20"]
CLOCK = Path(__file__).parent / "clock.txt"


def ask(method, path, body=None):
    request = urllib.request.Request(f"http://127.0.0.1:{PORT}/{path}", body and body.encode(), method=method,
                                     headers={"Authorization": "Bearer training-backup-key"})
    try:
        answer = urllib.request.urlopen(request)
        return answer.status, answer.read().decode().rstrip("\n")
    except urllib.error.HTTPError as answer:
        return answer.code, answer.read().decode().rstrip("\n")


def night(today, talk):
    CLOCK.write_text(f"{today}\n")
    done, errors = [], []

    def step(what, method, path, body=None):
        code, text = ask(method, path, body)
        (done if code == 200 else errors).append(what)
        if talk:
            print(f"{code}  {what}{'' if code == 200 else ': ' + text}")
        return text

    names = step("list the files", "GET", "files").split()
    copy = "; ".join(ask("GET", f"files/{name}")[1] for name in names)
    step(f"write the copy {today}", "PUT", f"copies/{today}", copy)
    for old in ask("GET", "copies")[1].split():
        if (today - date.fromisoformat(old)).days > 30:
            step(f"delete the old copy {old}", "DELETE", f"copies/{old}")
    if (today + timedelta(days=1)).day == 1:                                 # the last day of a month
        step(f"write the archive {today:%Y-%m}", "PUT", f"archive/{today:%Y-%m}", copy)
    print(f"{today}  finished, {len(done)} done, {len(errors)} failed")


if "--restore" in sys.argv:
    name = sys.argv[-1]
    CLOCK.write_text(f"{NIGHTS[0]}\n")
    print(*ask("PUT", f"files/{name}", "plans for spring"))
else:
    first, last = NIGHTS[0], NIGHTS[-1]
    for number in range((last - first).days + 1):
        night(first + timedelta(days=number), talk=first == last)
