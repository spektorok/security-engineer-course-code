"""VULNERABLE ON PURPOSE, training only. Whoever asks gets a permission with their own name on it."""
from common import serve


def who_may_read(origin):
    return origin


if __name__ == "__main__":
    serve(who_may_read)
