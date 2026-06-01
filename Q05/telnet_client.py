import socket
import sys
import threading

SERVER_IP = '' #configurar IP 
PORT = 8080

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))

def listen_server():
    while True:
        try:
            data = client.recv(1024)
            if not data:
                print("\nConexão encerrada pelo servidor.")
                break
            sys.stdout.write(data.decode('utf-8'))
            sys.stdout.flush()
        except:
            break

thread_listen = threading.Thread(target=listen_server, daemon=True)
thread_listen.start()

try:
    while True:
        command = input()
        client.sendall((command + '\n').encode('utf-8'))
        if command.lower() == 'exit':
            break
except KeyboardInterrupt:
    print("\nFechando cliente.")
finally:
    client.close()
