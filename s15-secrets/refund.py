"""The invoice service sends one refund to anna. It takes the key from a file, not from the code.

  python3 refund.py              our service, the key is in pay.key (or in the file named in PAY_KEY_FILE)
  python3 refund.py old.key      a stranger: somebody else's key, and the money goes to the stranger
"""
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

stranger = len(sys.argv) > 1
who, to = ("stranger", "stranger") if stranger else ("invoices", "anna")
key = Path(sys.argv[1] if stranger else os.environ.get("PAY_KEY_FILE", "pay.key")).read_text().split()[-1]
request = urllib.request.Request("http://127.0.0.1:8015/refund", method="POST", data=f"to={to}".encode(),
                                 headers={"Authorization": f"Bearer {key}", "User-Agent": who})
try:
    print(f"{who}:", urllib.request.urlopen(request).read().decode().strip())
except urllib.error.HTTPError as error:
    print(f"{who}:", error.read().decode().strip())
