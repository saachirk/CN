import socket
serverName="127.0.0.1"
serverPort=12000
serverSocket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
serverSocket.bind((serverName,serverPort))
print("The server is ready to receive")
while True:
    data,clientAddress=serverSocket.recvfrom(2048)
    filename=data.decode()
    try:
        with open(filename,"r") as file:
            filecontents=file.read(1024)
        serverSocket.sendto(filecontents.encode(),clientAddress)
        print("File contents sent successfully")
    except FileNotFoundError:
        serverSocket.sendto(b"File not found",clientAddress)