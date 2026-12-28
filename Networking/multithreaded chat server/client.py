import socket 
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect(("localhost",12345))
while True:
    message = input("enter message:")
    if message.lower() == "stop":
        break
    client.send(message.encode())
    response = client.recv(1024)
    print("Server:",response.decode())
client.close()