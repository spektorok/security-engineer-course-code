"""STILL VULNERABLE, training only. A home-made repair: throw the word script away."""
from before import SCRIPT, search_html
from common import serve


def note_html(note):
    return f"<i>{note.replace('script', '')}</i>"


if __name__ == "__main__":
    serve(note_html, search_html, SCRIPT)
