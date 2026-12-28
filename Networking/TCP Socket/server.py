import socket
#create socket
server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#bind IP and port
server.bind(("localhost",12345))
#listen for connection
server.listen(5)
print("Server is waiting for connection...")
#Accept client
client,address = server.accept()
print("Connected:",address)
#Receive message
message = client.recv(1024)
print("Client says:", message.decode())
#Send response
client.send("Hello Client!".encode())
#Close connection
client.close()
server.close()

