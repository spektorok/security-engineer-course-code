"""Strange words for every place on the page. Start before.py or after.py, then: python3 test_page.py
The exit code is 1 if the page gives the words back as they were, so a build can stop the release."""
import sys
from urllib.parse import urlencode

from note import call, login

WORDS = ["<b>urgent</b>", '<img src="x" onerror="1">', '" onmouseover="1']
anna, olga = login("anna"), login("olga")
bad = 0
for word in WORDS:
    call("/note", anna, {"note": word})
    for place, address in (("note  ", "/"), ("search", "/?" + urlencode({"text": word}))):
        raw = word in call(address, olga).read().decode()
        bad += raw
        print("HOLE" if raw else "ok  ", place, word)
print("problems:", bad)
sys.exit(1 if bad else 0)
