import socket
import threading

def handle_client (conn, addr):
    print (f"[NEW CONNECTION] {addr} connected.")
    connected = True
    while connected:
        msg = conn.recv (1024).decode()
        if not msg:
            break        
        print (f"[{addr}] Received: {msg}")
        response = f"Server processed: {msg.upper()}"
        conn.send (response.encode())
        connected = False 

    conn.close()
    print (f"[DISCONNECTED] {addr}")

def start_server():
    server = socket.socket (socket.AF_INET, socket.SOCK_STREAM)
    server.bind (('localhost', 9999))
    server.listen()
    print ("[STARTING] Server is listening on port 9999...")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread (target=handle_client, args=(conn, addr))
        thread.start()
        print (f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

start_server()