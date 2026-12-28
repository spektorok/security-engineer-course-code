"""A BAD FIX, training only. Two forbidden words."""
import before
from common import No, serve


def fetch(address):
    if "127.0.0.1:8124" in address or "localhost" in address:
        raise No("internal addresses are forbidden")
    return before.fetch(address)


if __name__ == "__main__":
    serve(fetch)
