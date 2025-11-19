import xmlrpc.client
import threading

def client_task(user_id, code_snippet):
    proxy = xmlrpc.client.ServerProxy("http://localhost:9000/")
    
    print(f"[User {user_id}] Sending Code: {code_snippet}")
    result = proxy.run(code_snippet)
    print(f"✅ [User {user_id}] Received Result: {result}")

print("--- CLIENT SIMULATION ---")

# Define 3 different code tasks
task1 = "5 + 5 + 10"              # Arithmetic
task2 = "sorted([9, 1, 5, 2])"    # Sorting Algorithm
task3 = "'hello world'.upper()"   # String Manipulation

# Create 3 Threads to hit server simultaneously
t1 = threading.Thread(target=client_task, args=(1, task1))
t2 = threading.Thread(target=client_task, args=(2, task2))
t3 = threading.Thread(target=client_task, args=(3, task3))

t1.start()
t2.start()
t3.start()

# Wait for all to finish
t1.join(); t2.join(); t3.join()