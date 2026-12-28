"""Fixed, one more layer. The browser itself says where the click was made."""
import tokens
from common import PORT, serve

OUR_PAGE = f"http://127.0.0.1:{PORT}"


def from_our_page(headers):
    if "Sec-Fetch-Site" in headers:
        return headers["Sec-Fetch-Site"] == "same-origin"
    return headers.get("Origin") == OUR_PAGE  # an old browser, or a site without HTTPS


def allowed(headers, form, session):
    return from_our_page(headers) and tokens.allowed(headers, form, session)


if __name__ == "__main__":
    serve(tokens.COOKIE, tokens.field, allowed)
