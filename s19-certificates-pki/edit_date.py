"""Changes the last day inside site.pem, the way a cheater would, and writes edited.pem.
The signature stays the old one, so the check must say no."""
import re
import ssl

der = ssl.PEM_cert_to_DER_cert(open("site.pem").read())
first, last = re.findall(rb"\d{12}Z", der)[:2]
later = b"%02d" % (int(last[:2]) + 1) + last[2:]
open("edited.pem", "w").write(ssl.DER_cert_to_PEM_cert(der.replace(last, later, 1)))
print("edited.pem: one more year, the signature is not touched")
