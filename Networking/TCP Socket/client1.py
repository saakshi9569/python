import socket
host = 'localhost'
port = 5001
obj = socket.socket()
obj.connect((host,port))
message = ' '
while True:
    if "stop" in message:
        break
    message = input("type message: ")
    obj.send(message.encode())
    data = obj.recv(1024).decode()
    print('Recevied from server: '+data)
obj.close()
