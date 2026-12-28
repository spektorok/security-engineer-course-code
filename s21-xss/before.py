"""VULNERABLE ON PURPOSE, training only. The words of people are glued into the page as they are."""
from common import serve

SCRIPT = 'document.querySelector("#tab").innerHTML = decodeURIComponent(location.hash.slice(1))'


def note_html(note):
    return f"<i>{note}</i>"


def search_html(text):
    return f'<form action="/search"><input name="text" size="60" value="{text}"><button>Search</button></form>'


if __name__ == "__main__":
    serve(note_html, search_html, SCRIPT)
