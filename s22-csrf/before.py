"""VULNERABLE ON PURPOSE, training only. The service asks who it is, but not where the click was made."""
from common import serve

COOKIE = "HttpOnly; Path=/"


def field(session):
    return ""


def allowed(headers, form, session):
    return True


if __name__ == "__main__":
    serve(COOKIE, field, allowed)
