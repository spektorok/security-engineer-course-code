"""Fixed version. The words of people stay words: every special sign is written in its safe form."""
from html import escape

from common import serve

SCRIPT = 'document.querySelector("#tab").textContent = decodeURIComponent(location.hash.slice(1))'


def note_html(note):
    return f"<i>{escape(note)}</i>"


def search_html(text):
    return f'<form action="/search"><input name="text" size="60" value="{escape(text)}"><button>Search</button></form>'


if __name__ == "__main__":
    serve(note_html, search_html, SCRIPT)
