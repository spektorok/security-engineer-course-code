"""The file storage of a company, lesson s12. Everything in it is made up. It listens on this computer only.

    python3 storage.py all.txt                    # port 8088: the backup program may do everything
    python3 storage.py cut.txt                    # port 8089: only what it used in two weeks
    python3 storage.py fixed.txt                  # port 8091: and what it needs once a month
    python3 storage.py all.txt --trial cut.txt    # port 8090: nothing is refused, but the journal says what would be

The file is a list of rights, one per line. It is read on every request. The date of the show is in clock.txt."""
import sys
import time
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).parent
RIGHTS = sys.argv[1]
TRIAL = sys.argv[3] if "--trial" in sys.argv else None
PORT = 8090 if TRIAL else {"all.txt": 8088, "cut.txt": 8089, "fixed.txt": 8091}[RIGHTS]
KEYS = {"training-backup-key": "backup", "training-denis-key": "denis"}     # keys are in lesson s15
SHELVES = {"files": {"contracts": "40 contracts", "salaries": "40 salaries", "plans": "plans for spring"},
           "copies": {}, "archive": {}}
LENT = {}                                           # a right given for a while: until when


def today():
    return date.fromisoformat((HERE / "clock.txt").read_text().strip())


def allowed(name, listed):
    return name in (HERE / listed).read_text().split() or time.time() < LENT.get(name, 0)


def needed(method, shelf, item):
    """Which right this request needs."""
    if method == "PUT" and shelf != "files" and item in SHELVES[shelf]:
        return ["copies.replace"]                   # a new copy is one thing, writing over an old one is another
    right = f"{shelf}.{ {'GET': 'read', 'PUT': 'write', 'DELETE': 'delete'}[method] }"
    if right == "copies.delete" and (today() - date.fromisoformat(item[:10])).days > 30:
        return ["copies.delete.old", right]         # the narrow right is enough for an old copy
    return [right]


class Storage(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do(self):
        who = KEYS.get(self.headers.get("Authorization", "").partition("Bearer ")[2])
        body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
        shelf, _, item = self.path.strip("/").partition("/")
        if not who:
            return self.send(401, "who are you?")
        if shelf == "lend":                         # the engineer lends a right for some minutes, with a reason
            if who != "denis":
                return self.send(403, "only the engineer lends rights")
            minutes, _, why = body.partition(" ")
            LENT[item] = time.time() + float(minutes) * 60
            print(f"{today()}  LENT      {item} for {minutes} min: {why}", flush=True)
            return self.send(200, f"{item} for {minutes} min")
        if shelf not in SHELVES:
            return self.send(404, "no such shelf")
        names = needed(self.command, shelf, item)
        if who != "denis" and not any(allowed(name, RIGHTS) for name in names):
            return self.write_down(403, names[0], item) or self.send(403, f"no right {names[0]}")
        if TRIAL and who != "denis" and not any(allowed(name, TRIAL) for name in names):
            print(f"{today()}  WOULD REFUSE  {names[0]}  {item}", flush=True)
        things = SHELVES[shelf]
        if self.command == "PUT":
            things[item] = body
        elif item and item not in things:
            return self.send(404, "no such thing")
        text = things.pop(item) if self.command == "DELETE" else things[item] if item else "\n".join(things)
        if who != "denis":
            self.write_down(200, names[0], item)
        self.send(200, f"deleted {item}" if self.command == "DELETE" else text)

    do_GET = do_PUT = do_DELETE = do

    def write_down(self, code, right, item):
        with open(HERE / f"journal-{PORT}.txt", "a") as journal:
            journal.write(f"{today()} backup {right} {item or '-'} {code}\n")
        if code == 403:
            print(f"{today()}  403  {right}  {item}", flush=True)

    def send(self, code, text):
        body = f"{text}\n".encode()
        self.send_response_only(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    SHELVES["archive"][f"{today().replace(day=1) - timedelta(days=1):%Y-%m}"] = "the archive of the last month"
    for number in range(1, 32):                     # and copies of the last 31 nights are already here
        SHELVES["copies"][str(today() - timedelta(days=number))] = "an old copy"
    print(f"storage http://127.0.0.1:{PORT}", f"{RIGHTS}, trial of {TRIAL}" if TRIAL else RIGHTS, flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Storage).serve_forever()
    except KeyboardInterrupt:
        pass
