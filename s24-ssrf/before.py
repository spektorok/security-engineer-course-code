"""VULNERABLE ON PURPOSE, training only. The service goes wherever the client says."""
from common import WE_FOLLOW, serve


def fetch(address):
    return WE_FOLLOW.open(address, timeout=3).read(2000).decode()


if __name__ == "__main__":
    serve(fetch)
