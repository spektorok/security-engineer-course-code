"""Signed tokens, the same as in lesson s09. Signatures are made and checked by the openssl program."""
import base64
import hashlib
import json
import subprocess
import tempfile
import time


def b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def unb64(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def sha256(text):
    return b64(hashlib.sha256(text.encode()).digest())


def openssl(*args, data=b""):
    return subprocess.run(["openssl", *args], input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def sign(claims, private):
    text = b64(b'{"alg": "RS256", "typ": "JWT"}') + "." + b64(json.dumps(claims).encode())
    return text + "." + b64(openssl("dgst", "-sha256", "-sign", private, data=text.encode()).stdout)


def read(token):
    """What the token says. It proves nothing yet."""
    return json.loads(unb64(token.split(".")[1]))


def why_not(token, issuer, public):
    """Four checks of lesson s09: alg, issuer, the issuer's own key, time. The fifth one, aud, is up to the caller."""
    try:
        head, claims, signature = token.split(".")
        said, alg = read(token), json.loads(unb64(head))["alg"]
        with tempfile.NamedTemporaryFile() as file:
            file.write(unb64(signature))
            file.flush()
            fits = openssl("dgst", "-sha256", "-verify", public, "-signature", file.name, data=f"{head}.{claims}".encode()).returncode == 0
        if alg != "RS256":
            return "a wrong alg"
        if said["iss"] != issuer:
            return "made by somebody else"
        if not fits:
            return "the signature does not fit"
        if said["exp"] <= time.time():
            return "too old"
    except (ValueError, KeyError, IndexError):
        return "this is not a token"
