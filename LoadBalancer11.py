import time

class BackendServer:
    def __init__ (self, name):
        self.name = name
    
    def handle_request (self, req_id):
        print (f"[Server {self.name}]: Processing Request #{req_id}...")
    
class LoadBalancer:
    def __init__ (self, servers):
        self.servers = servers
        self.current_index = 0

    def forward_request (self, req_id):
        selected_server = self.servers[self.current_index]
        print(f"[Load Balancer]: Routing Request #{req_id} to Server {selected_server.name}")
        selected_server.handle_request (req_id)
        self.current_index = (self.current_index + 1) % len (self.servers)

backends = [BackendServer ("A"), BackendServer ("B"), BackendServer ("C")]
lb = LoadBalancer (backends)
for i in range (1, 8):
    lb.forward_request (i)
    time.sleep (0.5)


