"""The staff office, lesson s10.   python3 admin.py hire igor sales | move igor accounting | leave igor"""
import sys
import urllib.parse
import urllib.request

form = dict(zip(("what", "who", "group"), sys.argv[1:]))
print(urllib.request.urlopen("http://127.0.0.1:8081/admin", urllib.parse.urlencode(form).encode()).read().decode(), end="")
