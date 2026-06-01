import socket

SERVER_IP = '' #configurar IP 
PORT = 8080

client_tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_tcp.connect((SERVER_IP, PORT)) 

msg = "Testando echo do servidor TCP."
client_tcp.sendall(msg.encode('utf-8'))

answer = client_tcp.recv(1024)
print(f"Resposta TCP: {answer.decode('utf-8')}")

client_tcp.close()