import xmlrpc.client
print ("--- CLIENT STARTED ---")
proxy = xmlrpc.client.ServerProxy ("http://localhost:8000/")
a, b = 10, 20
print (f"\n[Client] Marshalling data ({a}, {b}) and invoking 'add'...")
result = proxy.add(a, b)
print (f"[Client] Received Return Value: {result}")
a, b = 100, 50
print (f"\n[Client] Marshalling data ({a}, {b}) and invoking 'sub'...")
result = proxy.sub(a, b)
print (f"[Client] Received Return Value: {result}")
a, b = 5, 5
print (f"\n[Client] Marshalling data ({a}, {b}) and invoking 'mul'...")
result = proxy.mul(a, b)
print (f"[Client] Received Return Value: {result}")