
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

remote_ip = "127.0.0.1"
remote_port = 8000

s.connect((remote_ip, remote_port))

while True:
    msg = input("Client >> ").strip()

    s.sendall(msg.encode())

    if msg == "exit":
        break

    risposta = s.recv(4096).decode().strip()

    print("Server:", risposta)

    if risposta == "exit":
        break
    if risposta == "":
        break

s.close()
