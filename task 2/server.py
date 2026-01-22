import socket
import threading
import sys

if len(sys.argv) != 2:
    print("Usage: python server.py <PORT>")
    sys.exit(1)

PORT = int(sys.argv[1])

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", PORT))
server_socket.listen(10)
print(f"[SERVER] Listening on port {PORT}")

clients = []

def handle_client(client_socket, client_address):
    try:
        role = client_socket.recv(1024).decode().strip()
        print(f"[SERVER] {client_address} connected as {role}")

        clients.append((client_socket, role))

        while True:
            data = client_socket.recv(1024)
            if not data:
                break

            message = data.decode().strip()
            print(f"[PUBLISHER {client_address}]: {message}")

            # send messages only to subscribers
            for sock, r in clients:
                if r == "SUBSCRIBER":
                    sock.sendall(message.encode())

    except:
        pass

    finally:
        print(f"[SERVER] {client_address} disconnected")
        clients.remove((client_socket, role))
        client_socket.close()

while True:
    client_socket, client_address = server_socket.accept()
    thread = threading.Thread(
        target=handle_client,
        args=(client_socket, client_address)
    )
    thread.start()
