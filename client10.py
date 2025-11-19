import socket
import threading
import time

def send_request (client_id, message):
    client = socket.socket (socket.AF_INET, socket.SOCK_STREAM)
    client.connect (('localhost', 9999)) 
    print (f"[Client {client_id}] Sending: {message}")
    client.send (message.encode())  
    response = client.recv (1024).decode()
    print (f"[Client {client_id}] Response: {response}")
    client.close()

print ("--- CLIENT SIMULATION STARTED ---")
t1 = threading.Thread (target=send_request, args=(1, "hello"))
t2 = threading.Thread (target=send_request, args=(2, "distributed systems"))
t3 = threading.Thread (target=send_request, args=(3, "python rocks"))
t1.start()
t2.start()
t3.start()
t1.join(); 
t2.join(); 
t3.join()
print ("--- CLIENT SIMULATION FINISHED ---")