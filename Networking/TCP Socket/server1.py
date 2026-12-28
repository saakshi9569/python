import socket
host = "localhost"
port = 5001
server = socket.socket()
server.bind((host,port))
server.listen()
conn,addr = server.accept()
print("Connection from: "+str(addr))
data1 = " "
while True:
    if "stop" in data1:
        break
    data = conn.recv(1024).decode()
    print("from client: "+ str(data))
    data1= input("type message: ")
    conn.send(data1.encode())
conn.close()


