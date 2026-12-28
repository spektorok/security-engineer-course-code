"""Anna writes a note to her invoice, then we look at the page that Olga's browser receives.

  python3 note.py plain       an ordinary note
  python3 note.py bold        a note with HTML inside
  python3 note.py code        a note with code inside
  python3 note.py picture     code again, but without the word script
  python3 note.py "any text"  your own note
"""
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "http://127.0.0.1:8021"
NOTES = {
    "plain": "paper for O'Neil, 5 < 7",
    "bold": "<b>urgent</b>",
    "code": '<script>fetch("/report").then(a => a.text()).then(t => document.body.append(t))</script>',
    "picture": '<img src="x" onerror="document.body.append(\'code from the picture\')">',
}


class Stay(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def call(path, sid="", form=None):
    data = urllib.parse.urlencode(form).encode() if form else None
    try:
        return urllib.request.build_opener(Stay).open(urllib.request.Request(SITE + path, data, {"Cookie": sid}), timeout=5)
    except urllib.error.HTTPError as answer:
        return answer


def login(name):
    return call("/login", form={"name": name, "password": name + "-test"}).headers["Set-Cookie"].split(";")[0]


if __name__ == "__main__":
    note = NOTES.get(sys.argv[1], sys.argv[1])
    print("Anna writes: ", note)
    call("/note", login("anna"), {"note": note})
    page = call("/", login("olga")).read().decode()
    print("Olga gets:   ", page.split("Note: ")[1].split("</li>")[0])
