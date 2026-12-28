"""The training invoice service. Now companies buy it. All decisions about the entry are in one file: design/NAME.json
python3 service.py weak | strong          http://127.0.0.1:8036, only for this computer, all people and passwords are invented"""
import hashlib
import hmac
import http.server
import json
import pathlib
import secrets
import sys

HERE = pathlib.Path(__file__).parent
# a company, its own login service and the key that checks its answers (training keys, not real ones)
COMPANIES = {"teapots": {"issuer": "login.teapots.example", "key": b"training-only-teapots", "domain": "teapots.example"},
             "mugs": {"issuer": "login.mugs.example", "key": b"training-only-mugs", "domain": "mugs.example"}}
PEOPLE = {("login.teapots.example", "t-1"): {"name": "olga", "email": "olga@teapots.example", "company": "teapots", "password": "Spring-2027", "active": True},
          ("login.teapots.example", "t-2"): {"name": "igor", "email": "igor@teapots.example", "company": "teapots", "password": "Autumn-2026", "active": True},
          ("login.mugs.example", "m-1"): {"name": "stranger", "email": "me@mugs.example", "company": "mugs", "password": "x", "active": True}}
INVOICES = {"1002": {"company": "teapots", "sum": 9400}, "2001": {"company": "mugs", "sum": 300}}
sessions = {}


def signed(issuer, claims):
    """what a company login service sends: who came, and a signature"""
    company = next(c for c in COMPANIES.values() if c["issuer"] == issuer)
    text = json.dumps({"iss": issuer, **claims}, sort_keys=True)
    return {"token": text, "signature": hmac.new(company["key"], text.encode(), hashlib.sha256).hexdigest()}


def find_person(claims):
    if DESIGN["find the person by"] == "email":
        return next((p for p in PEOPLE.values() if p["email"] == claims["email"]), None)
    return PEOPLE.get((claims["iss"], claims["sub"]))


class Service(http.server.BaseHTTPRequestHandler):
    def reply(self, code, **data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def person(self):
        person = sessions.get(self.headers.get("X-Session"))
        if person and not person["active"] and DESIGN["when a person leaves"] == "close the sessions":
            return None
        return person

    def open_session(self, person):
        if not person or not person["active"]:
            return self.reply(403, error="we do not know you")
        number = secrets.token_urlsafe(16)
        sessions[number] = person
        self.reply(200, session=number, name=person["name"], company=person["company"])

    def do_GET(self):
        person = self.person()
        if not person:
            return self.reply(401, error="sign in")
        invoice = INVOICES.get(self.path.split("/")[-1])
        if invoice and DESIGN["an invoice opens for"] == "its company" and invoice["company"] != person["company"]:
            invoice = None
        self.reply(200, **invoice) if invoice else self.reply(404, error="no such invoice")

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/company-login":
            claims = json.loads(data["token"])
            if not hmac.compare_digest(signed(claims["iss"], {k: v for k, v in claims.items() if k != "iss"})["signature"], data["signature"]):
                return self.reply(403, error="bad signature")
            return self.open_session(find_person(claims))
        if self.path == "/password":
            if not DESIGN["password next to the company login"]:
                return self.reply(403, error="use the login of your company")
            return self.open_session(next((p for p in PEOPLE.values() if (p["email"], p["password"]) == (data["email"], data["password"])), None))
        if self.path == "/claim-domain":
            if DESIGN["a company domain is"] != "typed in a form":
                return self.reply(403, error="put this line into the DNS of the domain first")
            return self.reply(200, message=f"{data['domain']} now signs in through {data['company']}")
        if self.path == "/leaves":
            for person in PEOPLE.values():
                if person["name"] == data["name"]:
                    person["active"] = False
            return self.reply(200, message="done")
        self.reply(404)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    DESIGN = json.loads((HERE / "design" / f"{sys.argv[1]}.json").read_text())
    print(f"service is ready, design: {sys.argv[1]}", flush=True)
    try:
        http.server.ThreadingHTTPServer(("127.0.0.1", 8036), Service).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
