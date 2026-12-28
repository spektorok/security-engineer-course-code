"""ALMOST FIXED, training only. A list of places where logos live. But the answer may send us further."""
from urllib.parse import urlsplit

import before
from common import No, serve

LOGO_STORES = {("http", "127.0.0.1", 8324)}


def check(address):
    url = urlsplit(address)
    if (url.scheme, url.hostname, url.port) not in LOGO_STORES:
        raise No("logos are taken from our store only")


def fetch(address):
    check(address)
    return before.fetch(address)


if __name__ == "__main__":
    serve(fetch)
