import socket
import threading
def handle_client(client, address):
    print("Connected:", address)
    while True:
        try:
            message = client.recv(1024).decode()
            if "stop" in message:
                break
            print("Client: ",message)
            response = "Message received by server"
            client.send(response.encode())
        except ConnectionError:
            break
    client.close()
    print("Disconnected:", address)
server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(("localhost",12345))
server.listen()
print("Server started...")
while True:
    client, address = server.accept()
    thread = threading.Thread(target = handle_client, args=(client,address))
    thread.start()