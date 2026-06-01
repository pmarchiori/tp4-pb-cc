import socket

SERVER_IP = '' #configurar IP 
PORT = 8080

client_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

msg = "Testando echo do servidor UDP."
client_udp.sendto(msg.encode('utf-8'), (SERVER_IP, PORT))

answer, server_addr = client_udp.recvfrom(1024)
print(f"Resposta UDP de {server_addr}: {answer.decode('utf-8')}")

client_udp.close()
