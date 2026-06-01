import socket
import subprocess

HOST = '0.0.0.0'
PORT = 8080

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Servidor Telnet aguardando conexões na porta {PORT}")

while True:
    client_sock, client_addr = server.accept()
    print(f"Conexão Telnet estabelecida com: {client_addr}")

    client_sock.sendall(b"Conectado ao servidor Telnet\n$ ")

    try:
        while True:
            data = client_sock.recv(1024)   
            if not data:
                break

            command = data.decode('utf-8').strip()

            if command.lower() == 'exit':
                client_sock.sendall(b"Encerrando sessao.\n")
                break

            if command:
                print(f"[Executando]: {command}")
                try:
                    output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
                except subprocess.CalledProcessError as e:
                    output = e.output 
                client_sock.sendall(output + b"\n$ ")
            else:
                client_sock.sendall(b"$ ")

    except Exception as e:
        print(f"Erro na conexao: {e}")
    finally:
        client_sock.close()
        print(f"Conexão com {client_addr} encerrada.")