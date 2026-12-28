"""A stand-in for the cafe Wi-Fi: it passes everything on to the site and shows what it sees.
It listens on 127.0.0.1:8017 and talks only to 127.0.0.1:8018, to our own training site.

  python3 wire.py            only looks
  python3 wire.py change     changes one byte in the answer of the site
"""
import re
import socket
import sys
import threading

CHANGE = sys.argv[1:] == ["change"]
KINDS = {20: "service mark", 21: "alarm", 22: "handshake", 23: "noise"}
HELLO = {1: "hello from the program", 2: "hello from the site"}


def show(side, name, data):
    print(f"{side}  {name:23} {len(data):5} bytes", end="", flush=True)
    if name == "plain text":
        print("\n    " + "\n    ".join(data.decode(errors="replace").split("\r\n")), flush=True)
        return
    words = dict.fromkeys(t.decode() for t in re.findall(rb"[A-Za-z][A-Za-z .]{8,}", data))
    print("   I can read: " + ", ".join(words) if words else "", flush=True)


def exactly(sock, count):
    data = b""
    while len(data) < count:
        part = sock.recv(count - len(data))
        if not part:
            return None
        data += part
    return data


def passing(source, target, side, noises):
    changed = False
    try:
        while head := exactly(source, 5):
            if head[0] not in KINDS:                      # not TLS: plain text
                data = head + source.recv(65536)
                show(side, "plain text", data)
                target.sendall(data)
                continue
            body = exactly(source, int.from_bytes(head[3:5], "big"))
            if head[0] != 20:
                show(side, HELLO.get(body[0], "handshake") if head[0] == 22 else KINDS[head[0]], body)
            noises[side] += head[0] == 23
            if CHANGE and side == "site    >" and noises["program >"] and not changed:
                changed = True
                body = body[:9] + bytes([body[9] ^ 1]) + body[10:]
                print("          I changed one byte here", flush=True)
            target.sendall(head + body)
    except OSError:
        pass
    finally:
        for end in (source, target):
            try:
                end.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass


listener = socket.create_server(("127.0.0.1", 8017))
print("Wi-Fi is ready", flush=True)
while True:
    try:
        program, _ = listener.accept()
    except KeyboardInterrupt:
        break
    site = socket.create_connection(("127.0.0.1", 8018))
    print("--- a new conversation", flush=True)
    noises = {"program >": 0, "site    >": 0}
    threading.Thread(target=passing, args=(program, site, "program >", noises), daemon=True).start()
    threading.Thread(target=passing, args=(site, program, "site    >", noises), daemon=True).start()
