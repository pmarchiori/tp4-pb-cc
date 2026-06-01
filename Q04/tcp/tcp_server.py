import socket

HOST = '0.0.0.0'
PORT = 8080

server_tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_tcp.bind((HOST, PORT))
server_tcp.listen(1) 

print(f"Servidor TCP aguardando conexão na porta {PORT}")

while True:
    client_sock, client_addr = server_tcp.accept()
    print(f"Conexão TCP aceita de {client_addr}")

    try:
        while True:
            data = client_sock.recv(1024) 
            if not data:
                break 

            msg = data.decode('utf-8')
            print(f"[TCP] Recebido: {msg}")

            client_sock.sendall(f"ECHO TCP: {msg.upper()}".encode('utf-8'))
    except ConnectionResetError:
        print("Cliente desconectado.")
    finally:
        client_sock.close()