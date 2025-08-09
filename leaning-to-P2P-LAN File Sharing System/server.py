import socket
import threading
#import time

PORT = 5050
SERVER =socket.gethostbyname(socket.gethostname())
ADDR =(SERVER,PORT)
#print(SERVER.gethostname())

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(ADDR)

def handle_client(conn,addr):
    

def start():
    server.listen()
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn,addr))
        thread.start()
        print(f"[ACTIVE_CONNECTIONS] {threading.activeCount() - 1}")


print("[STARTING] server is starting ...")
start()

