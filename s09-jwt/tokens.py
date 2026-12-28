"""The sign-in service of lesson s09, its last step only: it makes signed tokens. Everyone in them is made up.

    python3 tokens.py      # makes new keys and puts tokens and public keys into this folder

The keys are new every time. Private keys never leave this program, public ones are for everybody.
Signatures are made by the openssl program, so there is nothing to install."""
import base64
import json
import pathlib
import subprocess
import tempfile
import time

HERE = pathlib.Path(__file__).parent
WORK, GUESTS = "http://127.0.0.1:8071", "http://127.0.0.1:8075"     # two sign-in services of one company


def b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def unb64(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def openssl(*args, data=b""):
    return subprocess.run(["openssl", *args], input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def pack(head, claims):
    """The first two parts of a token: what it is and what it says."""
    return b64(json.dumps(head).encode()) + "." + b64(json.dumps(claims).encode())


def main():
    with tempfile.TemporaryDirectory() as safe:
        private = {}
        for name in ("signin", "guests"):
            private[name] = f"{safe}/{name}-private.pem"
            openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048", "-out", private[name])
            (HERE / f"{name}-public.pem").write_bytes(openssl("pkey", "-in", private[name], "-pubout").stdout)

        hour = int(time.time()) + 3600
        anna = {"iss": WORK, "sub": "anna", "aud": "calendar", "scope": "calendar.read", "exp": hour}
        for file, key, claims in (
            ("anna", "signin", anna),
            ("photos", "signin", dict(anna, aud="photos", scope="photos.read")),
            ("old", "signin", dict(anna, exp=hour - 24 * 3600)),
            ("guest", "guests", dict(anna, iss=GUESTS)),       # an honest guest who took the name anna
            ("stolen", "guests", anna),                        # the guest key was stolen, and iss says "work"
        ):
            text = pack({"alg": "RS256", "typ": "JWT"}, claims)
            signature = openssl("dgst", "-sha256", "-sign", private[key], data=text.encode()).stdout
            (HERE / f"{file}.token").write_text(text + "." + b64(signature))
            print(f"{file}.token", flush=True)


if __name__ == "__main__":
    main()
