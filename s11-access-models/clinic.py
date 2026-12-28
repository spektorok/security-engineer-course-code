"""The program of a clinic, lesson s11. Everyone in it is made up. It listens on this computer only.

    python3 clinic.py                # port 8085: the job decides (roles)
    python3 clinic.py --more-roles   # port 8086: a role for every ward
    python3 clinic.py --fixed        # port 8087: the role, then the ward where the doctor is on duty now

The time of the show is in clock.txt, who is on duty is in schedule.txt. Both are read on every request."""
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

HERE = Path(__file__).parent
MORE, FIXED = "--more-roles" in sys.argv, "--fixed" in sys.argv
PORT = 8086 if MORE else 8087 if FIXED else 8085

ROLES = {                                    # what a job may open
    "doctor": {"card"},
    "desk": {"visit"},
    "accountant": {"invoice"},
    "guard": set(),
    "patient": set(),
    "doctor-therapy": {"card in therapy"},   # these two are for --more-roles only
    "doctor-surgery": {"card in surgery"},
}
STAFF = {"vera": ["doctor"], "gleb": ["doctor"], "rita": ["desk"], "olga": ["accountant"], "oleg": ["guard"],
         "anna": ["patient"], "boris": ["patient"]}
if MORE:
    STAFF.update(vera=["doctor-therapy"], gleb=["doctor-surgery"])
PATIENTS = {
    "anna": {"ward": "therapy", "card": "Anna: heart, second week", "visit": "Anna: Monday 10:00",
             "invoice": "Anna: invoice 1001, paid", "result": "Anna: blood test, normal"},
    "boris": {"ward": "surgery", "card": "Boris: knee, after the operation", "visit": "Boris: Tuesday 12:00",
              "invoice": "Boris: invoice 1002, open", "result": "Boris: x-ray, normal"},
}
SHARED = set()                               # (whose, what, for whom): the owner has opened it to one person
GLASS = {}                                   # (who, whose): until when, opened in an emergency


class Refuse(Exception):
    pass


def on_duty(name):
    """The ward where this person is on duty at this minute, or None."""
    now = (HERE / "clock.txt").read_text().strip()
    for line in (HERE / "schedule.txt").read_text().splitlines():
        who, ward, start, end = line.split()
        if who == name and (start <= now < end if start < end else now >= start or now < end):
            return ward


def check(name, whose, what):
    """May this person open this page? Says why not."""
    patient = PATIENTS[whose]
    if name == whose or (whose, what, name) in SHARED:                         # a link between two people
        return
    allowed = {right for role in STAFF[name] for right in ROLES[role]}         # everything that the roles give
    if what not in allowed and f"{what} in {patient['ward']}" not in allowed:
        raise Refuse(f"{'/'.join(STAFF[name])} may not open {what}")
    if FIXED and what == "card" and time.time() > GLASS.get((name, whose), 0):
        if on_duty(name) != patient["ward"]:
            raise Refuse(f"{name} is not on duty in {patient['ward']} now")


class Clinic(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        self.answer(lambda name, whose, what: check(name, whose, what) or PATIENTS[whose][what])

    def do_POST(self):
        form = {key: value[0] for key, value in parse_qs(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()).items()}
        self.answer(lambda name, whose, what: self.change(form, name, whose, what))

    def change(self, form, name, whose, what):
        if what == "role" and name == "denis":                                 # the engineer gives a role by hand
            STAFF[whose].append(form["role"])
            return f"{whose}: {', '.join(STAFF[whose])}"
        if what == "emergency" and "doctor" in STAFF[name] and form.get("reason"):
            GLASS[(name, whose)] = time.time() + 3600                          # for one hour
            print(f"!!!  EMERGENCY  {name} opened the card of {whose}: {form['reason']}. Sent to the head doctor.", flush=True)
            return PATIENTS[whose]["card"]
        if what in ("share", "unshare") and name == whose:
            (SHARED.add if what == "share" else SHARED.discard)((whose, "result", form["to"]))
            return f"result of {whose}: open to {', '.join(to for one, _, to in SHARED if one == whose) or 'nobody'}"
        raise Refuse(f"{name} may not do this")

    def answer(self, do):
        name = self.headers.get("Cookie", "").partition("session=demo-")[2]    # real sessions are in lesson s06
        parts = self.path.strip("/").split("/")
        try:
            if name not in STAFF and name != "denis":
                return self.send(401, "who are you?")
            code, text = 200, do(name, parts[0], parts[1])
        except Refuse as why:
            code, text = 403, str(why)
        except (KeyError, IndexError):
            code, text = 404, "no such page"
        print(f"{code}  {name:6} {self.path:14} {'' if code == 200 else text}".rstrip(), flush=True)
        self.send(code, text)

    def send(self, code, text):
        body = f"{code}  {text}\n".encode()
        self.send_response_only(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print(f"clinic http://127.0.0.1:{PORT}", "a role for every ward" if MORE else "role, then the ward on duty" if FIXED else "roles", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Clinic).serve_forever()
    except KeyboardInterrupt:
        pass
