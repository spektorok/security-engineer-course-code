"""Opens the page like a browser: shows the text and loads every picture by itself. python3 look.py 1"""
import html
import os
import re
import sys
import urllib.request

page = f"http://127.0.0.1:{os.environ.get('PORT', 8030)}/?letter={sys.argv[1] if len(sys.argv) > 1 else ''}"
text = urllib.request.urlopen(page).read().decode()
pictures = re.findall(r'<img src="(http://127\.0\.0\.1:8130/[^"]*)"', text)
print(html.unescape(re.sub(r"<title>.*?</title>|<[^>]*>", "", text)).strip())
for address in pictures:
    urllib.request.urlopen(address).read()
print(f"(pictures loaded: {len(pictures)})")
