import socket

HOST = '0.0.0.0'
PORT = 8080
server_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_udp.bind((HOST, PORT))

print(f"Servidor UDP ativo na porta {PORT}")

while True:
    data, client_addr = server_udp.recvfrom(1024)
    msg = data.decode('utf-8')

    print(f"[UDP] Recebido de {client_addr}: {msg}")

    answer = f"ECHO UDP: {msg.upper()}".encode('utf-8')
    server_udp.sendto(answer, client_addr)
