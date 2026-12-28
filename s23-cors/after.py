"""Fixed. A list with exact addresses, ours only."""
from common import serve

FRIENDS = {"http://127.0.0.1:8123"}


def who_may_read(origin):
    return origin if origin in FRIENDS else None


if __name__ == "__main__":
    serve(who_may_read)
