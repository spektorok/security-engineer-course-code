"""A small office network on your own computer. Five machines and five doors, all of them on 127.0.0.1.
Whoever comes through a door is a neighbour from that part of the network. The door asks the list of rules before it lets you go further.
python3 net.py flat | paper | list        Ctrl+C stops everything"""
import json
import pathlib
import socket
import sys
import threading

HERE = pathlib.Path(__file__).parent
MACHINES = {"invoices": 8350, "printer": 8351, "database": 8352, "copies": 8353, "old-reports": 8354}
DOORS = {"office": 8355, "guests": 8356, "vpn": 8357, "admins": 8358, "servers": 8359}
HELLO = {"invoices": "Invoices, please sign in", "printer": "Printer, paper is here", "database": "Database, clients: 1214",
         "copies": "Night copies, 14 files", "old-reports": "Old reports, password 1999"}


def allowed(door, machine):
    return machine in RULES[door] or "any" in RULES[door]


def listen(port, answer):
    server = socket.create_server(("127.0.0.1", port))
    while True:
        guest, _ = server.accept()
        threading.Thread(target=answer, args=(guest,), daemon=True).start()


def machine(name):
    def answer(guest):
        with guest:
            guest.sendall(HELLO[name].encode())
    return answer


def door(name):
    def answer(guest):
        with guest:
            where = guest.recv(100).decode().strip()
            if where in MACHINES and allowed(name, where):
                print(f"{name:<8} -> {where:<12} let through", flush=True)
                with socket.create_connection(("127.0.0.1", MACHINES[where])) as inside:
                    guest.sendall(inside.recv(200))
            else:
                print(f"{name:<8} -> {where:<12} SILENCE", flush=True)
                guest.settimeout(5)
                try:
                    guest.recv(1)        # says nothing, like a firewall
                except OSError:
                    pass
    return answer


if __name__ == "__main__":
    RULES = json.loads((HERE / "rules" / f"{sys.argv[1]}.json").read_text())
    for name, port in MACHINES.items():
        threading.Thread(target=listen, args=(port, machine(name)), daemon=True).start()
    for name, port in DOORS.items():
        threading.Thread(target=listen, args=(port, door(name)), daemon=True).start()
    print(f"network is ready, rules: {sys.argv[1]}", flush=True)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        print("\nstopped")
