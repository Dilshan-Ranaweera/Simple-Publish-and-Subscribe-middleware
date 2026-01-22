import socket
import sys
import threading

if len(sys.argv) != 4:
    print(f"Usage: python client.py <SERVER_IP> <PORT> <PUBLISHER|SUBSCRIBER>")
    sys.exit(1)

SERVER_IP = sys.argv[1]
PORT = int(sys.argv[2])
ROLE = sys.argv[3].upper()

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))

# send role to server
client_socket.sendall(ROLE.encode())

def receive_messages():
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break
            print(f"\n[MESSAGE]: {data.decode()}")

        except:
            break

if ROLE == "SUBSCRIBER":
    print("[CLIENT] Running as SUBSCRIBER")
    receive_messages()

# publishers send messages
elif ROLE == "PUBLISHER":
    print("[CLIENT] Running as PUBLISHER")
    # receive_messages()

    receiver_thread = threading.Thread(target=receive_messages, daemon=True)   #daemon thread runs in the background and automatically stops when the main program exists.
    receiver_thread.start()

    while True:
        message = input("Enter message: ")

        if message.lower() == "terminate":
            break

        client_socket.sendall(message.encode())

client_socket.close()
