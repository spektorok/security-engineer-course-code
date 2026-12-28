"""HALF FIXED, training only. The cookie stays at home when the click was made on another site."""
from before import allowed, field
from common import serve

COOKIE = "HttpOnly; SameSite=Lax; Path=/"

if __name__ == "__main__":
    serve(COOKIE, field, allowed)
