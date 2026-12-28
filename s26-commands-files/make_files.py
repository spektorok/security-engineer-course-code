# Creates the files for the demo next to this script: cat.png, card.html, both.png
import struct
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def png(width, height, rgb):
    rows = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(rows))
        + chunk(b"IEND", b"")
    )


PAGE = b"<h1>This page was uploaded as an avatar</h1><script>document.title='script is running'</script>\n"

(HERE / "cat.png").write_bytes(png(64, 64, (240, 140, 40)))
(HERE / "card.html").write_bytes(PAGE)
(HERE / "both.png").write_bytes(png(64, 64, (240, 140, 40)) + PAGE)  # a real picture with a page glued to its end
print("created: cat.png card.html both.png")
