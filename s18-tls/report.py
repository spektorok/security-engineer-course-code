"""The program that takes Olga's report. It goes through the cafe Wi-Fi, port 8017.

  python3 report.py http             no protection, shows a password
  python3 report.py https            checks the certificate of the site, shows a password
  python3 report.py old              the same, but TLS 1.2
  python3 report.py olga-report      shows its own certificate instead of a password
"""
import socket
import ssl
import sys

how = sys.argv[1]
secret = "X-Password: demo-olga\r\n" if how in ("http", "https", "old") else ""
context = ssl.create_default_context(cafile="root.pem")
if how == "old":
    context.maximum_version = ssl.TLSVersion.TLSv1_2
if not secret:
    context.load_cert_chain(f"{how}-chain.pem", f"{how}-key.pem")
try:
    line = socket.create_connection(("127.0.0.1", 8017))
    if how != "http":
        line = context.wrap_socket(line, server_hostname="invoices.localhost")
    line.sendall(f"GET /report HTTP/1.0\r\n{secret}\r\n".encode())
    print(line.makefile().read().splitlines()[-1])
except (ssl.SSLError, ConnectionError, IndexError) as error:
    print("no conversation:", getattr(error, "reason", None) or type(error).__name__)
