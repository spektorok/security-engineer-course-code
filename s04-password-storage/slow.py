"""The slow hash for lesson s04: Argon2id if this computer has it, otherwise a close relative.

A stored line looks like this, and everything needed for a later check is inside it:
    $argon2id$v=19$m=19456,t=2,p=1$<salt>$<hash>

Argon2id is computed by the openssl program (3.2 or newer), because Python has no Argon2 of its own.
That is fine for a lesson with made-up passwords and wrong for a real site: while openssl runs, the
password is visible in the list of processes. A real site uses a library, for example argon2-cffi."""
import base64
import hashlib
import secrets
import shutil
import subprocess

M, T, P = 19456, 2, 1                     # 19 MiB of memory, 2 passes, 1 lane: the OWASP minimum


def b64(data):
    return base64.b64encode(data).decode().rstrip("=")


def unb64(text):
    return base64.b64decode(text + "=" * (-len(text) % 4))


def argon2id(password, salt, m=M, t=T, p=P):
    out = subprocess.run(
        ["openssl", "kdf", "-keylen", "32", "-kdfopt", f"hexpass:{password.encode().hex()}", "-kdfopt", f"hexsalt:{salt.hex()}",
         "-kdfopt", f"memcost:{m}", "-kdfopt", f"iter:{t}", "-kdfopt", f"lanes:{p}", "ARGON2ID"],
        capture_output=True, text=True)
    data = bytes.fromhex(out.stdout.strip().replace(":", "")) if out.returncode == 0 else b""
    if len(data) != 32:                   # old programs print nothing and still say "done": an empty hash fits any password
        raise OSError(out.stderr or "no Argon2id in this openssl")
    return data


def pick():
    if shutil.which("openssl"):
        try:
            argon2id("test", b"0" * 16, m=64, t=1)
            return "argon2id"
        except OSError:
            pass
    return "scrypt" if hasattr(hashlib, "scrypt") else "pbkdf2-sha256"


KIND = pick()


def compute(kind, settings, password, salt):
    s = dict(pair.split("=") for pair in settings.split(","))
    if kind == "argon2id":
        return argon2id(password, salt, int(s["m"]), int(s["t"]), int(s["p"]))
    if kind == "scrypt":
        return hashlib.scrypt(password.encode(), salt=salt, n=2 ** int(s["ln"]), r=int(s["r"]), p=int(s["p"]),
                              maxmem=2 ** 28, dklen=32)
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, int(s["i"]))


SETTINGS = {"argon2id": f"m={M},t={T},p={P}", "scrypt": "ln=17,r=8,p=1", "pbkdf2-sha256": "i=600000"}


def make(password):
    """New line for the table: a fresh random salt every time."""
    salt = secrets.token_bytes(16)
    version = "$v=19" if KIND == "argon2id" else ""
    return f"${KIND}{version}${SETTINGS[KIND]}${b64(salt)}${b64(compute(KIND, SETTINGS[KIND], password, salt))}"


def check(password, line):
    """Take the settings and the salt from the line, compute again, compare."""
    parts = line.split("$")
    kind, (settings, salt, stored) = parts[1], parts[-3:]
    return secrets.compare_digest(compute(kind, settings, password, unb64(salt)), unb64(stored))
