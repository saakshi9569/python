import socket
import threading
clients = []
def broadcast(message, sender):
    for client in clients:
        try:
            if client!=sender:
                client.send(message)
        except:
            clients.remove(client)
            client.close()

def handle_client(client,address):
    print("Connected:", address)
    while True:
        try:
            message = client.recv(1024)
            if not message:
                break
            decoded_message = message.decode()
            if decoded_message.lower() =="stop":
                break
            print(f"Client {address}: {decoded_message}")

            #send message to all other clients
            broadcast(message, client)
        except ConnectionError:
            break
    if client in clients:
        clients.remove(client)
    client.close()
    print("Disconnected:", address)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost",12345))
server.listen()
print("server started...")
while True:
    client, address = server.accept()
    clients.append(client)
    thread = threading.Thread(target=handle_client, args=(client,address))
    thread.start()