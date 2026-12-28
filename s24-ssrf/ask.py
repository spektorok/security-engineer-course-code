"""Asks our service for an invoice with a logo, saves invoice.pdf and shows the text inside.

  python3 ask.py http://127.0.0.1:8324/anna.txt
"""
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


def ask(logo):
    page = "http://127.0.0.1:8024/invoice.pdf?" + urllib.parse.urlencode({"logo": logo})
    try:
        return urllib.request.urlopen(page, timeout=5).read()
    except urllib.error.HTTPError as error:
        return error.read()


def lines(answer):
    if not answer.startswith(b"%PDF"):
        return [answer.decode()]
    return [found.decode() for found in re.findall(rb"\((.*?)\) Tj", answer)]


if __name__ == "__main__":
    got = ask(sys.argv[1])
    if got.startswith(b"%PDF"):
        with open("invoice.pdf", "wb") as file:
            file.write(got)
    print("\n".join(lines(got)))
