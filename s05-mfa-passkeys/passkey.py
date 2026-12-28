"""What a passkey is made of, for lesson s05: the check on the server, and a pretend key for the terminal.

Signatures are made and checked by the openssl program, so nothing has to be installed.
A real site uses a ready library: it also reads the public key out of the authenticator's own data."""
import atexit
import base64
import hashlib
import json
import secrets
import shutil
import subprocess
import tempfile
from pathlib import Path

HASH = {-7: "sha256", -35: "sha384", -257: "sha256"}      # ES256, ES384, RS256: the numbers come from the standard
WORK = Path(tempfile.mkdtemp(prefix="s05-"))
atexit.register(shutil.rmtree, WORK, True)               # the practice keys go away with the program


def b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def unb64(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def openssl(*args, data=b""):
    return subprocess.run(["openssl", *args], input=data, capture_output=True)


# ---------- the server ----------

def why_not(answer, kind, challenge, origin, rp_id, key=None):
    """Go through the checks one by one. Returns the first reason to refuse, or None."""
    client, auth = unb64(answer["clientDataJSON"]), unb64(answer["authenticatorData"])
    said = json.loads(client)
    if said["type"] != kind:
        return "this is an answer to a different question"
    if said["challenge"] != challenge:
        return "this is not the number we have just sent"
    if said["origin"] != origin:                          # the browser writes the address, not the page and not Anna
        return f"signed on {said['origin']}, we are {origin}"
    if auth[:32] != hashlib.sha256(rp_id.encode()).digest():
        return "the key belongs to another site"
    if auth[32] & 0b101 != 0b101:                         # bit 0: a person was there, bit 2: finger, face or PIN
        return "nobody unlocked the key"
    if key:
        (WORK / "pub.der").write_bytes(unb64(key["publicKey"]))
        (WORK / "sig").write_bytes(unb64(answer["signature"]))
        done = openssl("dgst", f"-{HASH[key['alg']]}", "-verify", str(WORK / "pub.der"), "-keyform", "DER",
                       "-signature", str(WORK / "sig"), data=auth + hashlib.sha256(client).digest())
        if done.returncode:
            return "the signature does not fit the public key"
    return None


# ---------- Anna's browser and key, for the scenes in the terminal ----------

class Key:
    """One passkey. It remembers the site it was made for and never gives the private part away."""

    def __init__(self, rp_id):
        self.rp_id, self.id = rp_id, b64(secrets.token_bytes(16))
        self.private = WORK / f"{self.id}.pem"
        openssl("genpkey", "-algorithm", "EC", "-pkeyopt", "ec_paramgen_curve:P-384", "-out", str(self.private))
        self.public = openssl("pkey", "-in", str(self.private), "-pubout", "-outform", "DER").stdout

    def answer(self, kind, challenge, page, rp_id):
        client = json.dumps({"type": kind, "challenge": challenge, "origin": page}).encode()
        auth = hashlib.sha256(rp_id.encode()).digest() + bytes([0b101]) + bytes(4)
        done = openssl("dgst", "-sha384", "-sign", str(self.private), data=auth + hashlib.sha256(client).digest())
        return {"id": self.id, "clientDataJSON": b64(client), "authenticatorData": b64(auth), "signature": b64(done.stdout)}


def browser_sign(keys, challenge, page, rp_id):
    """What a browser does before it even wakes the key up: may this page ask for this site's key?"""
    host = page.split("//")[1].split(":")[0]
    if host != rp_id and not host.endswith("." + rp_id):
        raise PermissionError(f"SecurityError: a page on {host} may not ask for the key of {rp_id}")
    for key in keys:
        if key.rp_id == rp_id:
            return key.answer("webauthn.get", challenge, page, rp_id)
    raise PermissionError(f"NotAllowedError: there is no key for {rp_id}")
