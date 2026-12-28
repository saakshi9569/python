import socket
import threading
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost",12345))

#REceives messages from other clients
def receieve_messages():
    while True:
        try:
            message = client.recv(1024)
            if not message:
                break
            print("\n REceived:", message.decode())
        except ConnectionError:
            break
#Separate thread for receiving message
thread = threading.Thread(target=receieve_messages)
thread.daemon = True
thread.start()

#Send messages to server
while True:
    message = input("Enter message: ")
    client.send(message.encode())
    if message.lower() == "stop":
        break

client.close()