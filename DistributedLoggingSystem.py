import random

class Server:
    def __init__(self, server_id):
        self.id = server_id
        self.lamport_clock = 0
        # Simulate a broken physical clock (random offset)
        self.raw_clock_offset = random.randint(-5000, 5000) 
        self.logs = []

    def log_event(self, message):
        # 1. Update Logical Clock (Tick)
        self.lamport_clock += 1
        
        # 2. Create Log Entry
        log_entry = {
            "L_Time": self.lamport_clock,   # Synchronized Logical Time
            "Sid": self.id,                 # Tie-Breaker
            "Msg": message,
            "Raw_Time": 10000 + self.raw_clock_offset + self.lamport_clock # Simulated Physical Time
        }
        self.logs.append(log_entry)

    # Simulate receiving a message from another server (Updates clock)
    def sync_event(self, other_server_clock):
        self.lamport_clock = max(self.lamport_clock, other_server_clock) + 1

# --- SIMULATION ---

s1 = Server(1)
s2 = Server(2)
s3 = Server(3)

print("--- Generating Distributed Logs ---")

# 1. Independent Events
s1.log_event("CPU Overload")      # s1 clock -> 1
s2.log_event("Disk Check")        # s2 clock -> 1

# 2. Communicated Event (Anomaly Chain)
# S1 sends data to S2. S2 must happen AFTER S1.
s2.sync_event(s1.lamport_clock)   # s2 syncs with s1
s2.log_event("Received Data from S1") 

# 3. Concurrent Events (Tie-Breaking needed)
s3.log_event("User Login")        # s3 clock -> 1 (Same as s1's first event)
s1.log_event("System Crash")      # s1 clock -> 2

# --- CENTRALIZED LOGGING ---
print("\n--- Merging Logs (Central Log Manager) ---")

# Collect all logs
all_logs = s1.logs + s2.logs + s3.logs

# SORTING RULE:
# 1. Sort by Lamport Clock (Order)
# 2. If Clocks are equal, Sort by Server ID (Tie-Breaker)
sorted_logs = sorted(all_logs, key=lambda x: (x['L_Time'], x['Sid']))

print(f"{'Logical':<10} | {'Server':<6} | {'Raw Time (Unsynced)':<20} | {'Message'}")
print("-" * 60)

for log in sorted_logs:
    print(f"{log['L_Time']:<10} | {log['Sid']:<6} | {log['Raw_Time']:<20} | {log['Msg']}")