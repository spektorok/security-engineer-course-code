"""Fixed. Every form carries a secret number that only our own page knows."""
import secrets

from common import serve
from lax import COOKIE


def field(session):
    return f'<input type="hidden" name="number" value="{session["number"]}">'


def allowed(headers, form, session):
    return secrets.compare_digest(form.get("number", "").encode(), session["number"].encode())


if __name__ == "__main__":
    serve(COOKIE, field, allowed)
