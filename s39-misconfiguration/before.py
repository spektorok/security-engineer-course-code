"""VULNERABLE ON PURPOSE, training only. Four settings, and nobody has to break anything."""
from common import ask_rights, debug_page, serve

ADMIN_PASSWORD = "admin"  # as in the installation guide


def panel_is_for(user):
    return True


def error_page(error, number):
    return debug_page(error)


def may(user, invoice):
    try:
        return ask_rights(user, invoice) == "yes"
    except OSError:
        return True  # temporary: the rights service fell down and clients complained


if __name__ == "__main__":
    serve(ADMIN_PASSWORD, panel_is_for, error_page, may)
