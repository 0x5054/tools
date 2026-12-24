#!/usr/bin/python3

import socket

HOST = "127.0.0.1"
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    data, addr = s.recvfrom(1024)
    s.sendto(b'Hello from UDP socket!', addr)
    print("Recieved from client:", data.decode())
