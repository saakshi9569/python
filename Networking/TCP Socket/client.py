import socket
#create socket
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#connect to server
client.connect(("localhost",12345))
#send message
client.send("Hello Server!".encode())
#Receive response
response = client.recv(1024)
print("Server says:", response.decode())
#close connection
client.close()