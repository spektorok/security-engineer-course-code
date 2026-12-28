"""The first advice from the internet. With a cookie the browser refuses it."""
from common import serve


def who_may_read(origin):
    return "*"


if __name__ == "__main__":
    serve(who_may_read)
