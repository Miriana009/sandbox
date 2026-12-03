
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

local_host = "127.0.0.1"
local_port = 8000

s.bind((local_host, local_port))

print(f"Socket creata e associata a {local_host}:{local_port}")

s.listen(10)

print("Socket in ascolto")
print("Attesa connessione...")

conn, addr = s.accept()

ip_remote = addr[0]
port_remote = addr[1]

print(f"Connessione da {ip_remote}:{port_remote}")

while True:
    msg = conn.recv(4096).decode().strip()

    if not msg:
        break

    if msg == "exit":
        print("Il client ha terminato la comunicazione")
        break
      
    print("Client:", msg)

    risposta = input("Server >> ")
    conn.sendall(risposta.encode())

    if risposta == "exit":
        break
    if risposta == "":
        break
     
conn.close()
s.close()
