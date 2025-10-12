import socket
import threading

HOST = '127.0.0.1'
PORT = 9090

clients = []
nicknames = []

def broadcast(msg):
    for client in clients:
        client.send(msg)

def handle_client(client):
    while True:
        try:
            msg = client.recv(1024)
            broadcast(msg)
        except:
            idx = clients.index(client)
            clients.remove(client)
            client.close()
            nick = nicknames[idx]
            broadcast(f'{nick} покинул чат!'.encode('utf-8'))
            nicknames.remove(nick)
            break

def receive():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f'Сервер запущен на {HOST}:{PORT}')
    while True:
        client, address = server.accept()
        print(f'Подключился {address}')
        client.send('NICK'.encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)
        broadcast(f'{nickname} присоединился!'.encode('utf-8'))
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == '__main__':
    receive()
