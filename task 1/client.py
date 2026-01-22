import socket 
import sys

if len(sys.argv) != 3:
    print("Usage: python client.py <SERVER_IP> <PORT>")
    sys.exit(1)

SERVER_IP = sys.argv[1]
PORT = int(sys.argv[2])

# create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# connet to server
client_socket.connect((SERVER_IP, PORT))
print("[CLIENT]  Connected to server")

while True:
    message = input("Enter message: ")

    if message.lower() == "terminate":
        print("[CLIENT] Terminating connection")
        break

    client_socket.sendall(message.encode())

client_socket.close()