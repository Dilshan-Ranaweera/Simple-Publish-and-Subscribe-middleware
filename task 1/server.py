import socket
import sys

if len(sys.argv) != 2:
    print("Usage: python server.py <PORT>")
    sys.exit(1)

PORT = int(sys.argv[1])

# create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# bind socket to all network intrfaces on the port
server_socket.bind(("0.0.0.0", PORT))

server_socket.listen(1)

print(f"[SERVER] Listening on port {PORT}...")

# accept client connection
client_socket, client_address = server_socket.accept()
print(f"[SERVER] Client connected from {client_address}")

while True:
    data = client_socket.recv(1024)

    if not data:
        break

    message = data.decode().strip()
    print(f"[CLIENT]: {message}")

client_socket.close()
server_socket.close()
print("[SERVER] Connection closed")
