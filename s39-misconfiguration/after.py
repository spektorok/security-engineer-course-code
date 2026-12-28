"""Fixed. The same four places: closed until somebody opens them on purpose."""
import secrets

from common import DoNotKnow, ask_rights, serve

ADMIN_PASSWORD = secrets.token_urlsafe(12)  # a new one at every start, there is nothing to forget


def panel_is_for(user):
    return user == "admin"


def error_page(error, number):
    return f"something went wrong, tell us this number: {number}"


def may(user, invoice):
    try:
        word = ask_rights(user, invoice)
    except OSError:
        word = "no answer"
    if word == "yes":
        return True
    if word == "no":
        return False
    raise DoNotKnow


if __name__ == "__main__":
    print("the admin password, shown only here:", ADMIN_PASSWORD, flush=True)
    serve(ADMIN_PASSWORD, panel_is_for, error_page, may)
