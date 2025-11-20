from socket import *
import sys

serverSocket = socket(AF_INET, SOCK_STREAM)

# Preparar o socket do servidor
serverSocket.bind(('', 6789))
serverSocket.listen(1)

while True:
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()

    try:
        message = connectionSocket.recv(1024).decode()

        filename = message.split()[1]
        f = open(filename[1:])
        outputdata = f.read()

        # Cabeçalho HTTP 200 OK
        connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())

        # Envia o conteudo do arquivo
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())

        connectionSocket.close()

    except IOError:
        # Cabeçalho404
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        connectionSocket.send(
            "<html><body><h1>404 Not Found</h1></body></html>".encode()
        )

        connectionSocket.close()

serverSocket.close()
sys.exit()
