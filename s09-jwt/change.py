"""Two ways to turn Anna's token into Boris's, for our own calendar on this computer.

    python3 change.py      # makes name.token and alg.token out of anna.token

name.token: only the name is changed, the signature is the old one.
alg.token:  the token also says "check me with HS256", and the tag is made with the PUBLIC key as if it were a shared one."""
import hashlib
import hmac
import json
import sys

sys.dont_write_bytecode = True
from tokens import HERE, b64, pack, unb64

head, claims, signature = (HERE / "anna.token").read_text().split(".")
claims = json.loads(unb64(claims))
claims["sub"] = "boris"

(HERE / "name.token").write_text(pack(json.loads(unb64(head)), claims) + "." + signature)

text = pack({"alg": "HS256", "typ": "JWT"}, claims)
public = (HERE / "signin-public.pem").read_bytes()
(HERE / "alg.token").write_text(text + "." + b64(hmac.new(public, text.encode(), hashlib.sha256).digest()))
print("name.token\nalg.token")
