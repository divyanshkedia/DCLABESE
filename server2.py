from xmlrpc.server import SimpleXMLRPCServer
from socketserver import ThreadingMixIn
import threading
import time

# Create a Multithreaded RPC Server Class
class AsyncXMLRPCServer(ThreadingMixIn, SimpleXMLRPCServer): pass

def execute_snippet(code):
    # Get current thread name to PROVE multithreading
    t_name = threading.current_thread().name
    print(f"\n[{t_name}] Received Code: {code}")
    
    print(f"[{t_name}] Processing (Simulating heavy task)...")
    time.sleep(3) # Sleep to demonstrate concurrency
    
    try:
        # EXECUTE the string as Python code
        result = eval(code)
        print(f"[{t_name}] Execution Success. Result: {result}")
        return str(result)
    except Exception as e:
        print(f"[{t_name}] Error: {e}")
        return f"Error: {str(e)}"

# Setup Server
server = AsyncXMLRPCServer(("localhost", 9000))
server.register_function(execute_snippet, "run")

print("--- REMOTE CODE EXECUTION SERVER (Multi-threaded) ---")
print("Listening on Port 9000...")
server.serve_forever()