"""You stand in one part of the network. Which machines answer you?
python3 look.py office | guests | vpn | admins | servers"""
import socket
import sys

from net import DOORS, MACHINES

door = sys.argv[1]
reached = 0
for name in MACHINES:
    with socket.create_connection(("127.0.0.1", DOORS[door])) as talk:
        talk.settimeout(0.7)
        talk.sendall(name.encode())
        try:
            answer = talk.recv(200).decode()
            reached += 1
        except socket.timeout:
            answer = "... silence"
    print(f"{name:<12} {answer}")
print(f"\nfrom {door}: {reached} of {len(MACHINES)} answer")
