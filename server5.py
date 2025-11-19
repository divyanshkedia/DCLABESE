from xmlrpc.server import SimpleXMLRPCServer
def add(x, y):
    print(f"\n[Server] Received request: ADD {x} + {y}")
    print(f"[Server] Unmarshalled parameters: type {type(x)}")
    result = x + y
    print(f"[Server] Returning result: {result}")
    return result
def sub(x, y):
    print(f"\n[Server] Received request: SUB {x} - {y}")
    result = x - y
    print(f"[Server] Returning result: {result}")
    return result
def mul(x, y):
    print(f"\n[Server] Received request: MUL {x} * {y}")
    result = x * y
    print(f"[Server] Returning result: {result}")
    return result
server = SimpleXMLRPCServer(("localhost", 8000))
server.register_function(add, "add")
server.register_function(sub, "sub")
server.register_function(mul, "mul")
print("--- ARITHMETIC RPC SERVER RUNNING ---")
print("Waiting for client calls on Port 8000...")
server.serve_forever()