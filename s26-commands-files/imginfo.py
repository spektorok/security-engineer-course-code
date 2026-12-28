# A tiny "external program": prints the size of a PNG picture.
# In real sites this place is taken by ImageMagick, ExifTool, ffmpeg.
import struct
import sys

path = sys.argv[-1]
with open(path, "rb") as f:
    head = f.read(24)
if head[:8] != b"\x89PNG\r\n\x1a\n" or len(head) < 24:
    sys.exit("not a PNG")
width, height = struct.unpack(">II", head[16:24])
print(f"PNG {width}x{height}")
