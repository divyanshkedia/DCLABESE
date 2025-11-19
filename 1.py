import random

class BankServer:
    def __init__(self, id):
        self.id = id
        self.alive = True
        self.is_leader = False
        self.balance = 1000         # Shared Account Balance
        self.clock = random.randint(1, 100) # Random physical clock time

    # --- 1. Leader Election (Bully Algorithm) ---
    def elect_leader(self, all_servers):
        print(f"\n⚠️ [Node {self.id}] detects Leader Failure. Starting Bully Election...")
        
        # Find alive nodes with higher ID
        active_servers = [s for s in all_servers if s.alive]
        highest_node = max(active_servers, key=lambda x: x.id)
        
        # The highest ID node becomes leader
        highest_node.is_leader = True
        print(f"👑 [Node {highest_node.id}] wins election and is the NEW LEADER.")
        
        # Trigger Clock Sync immediately after election
        highest_node.sync_clocks(active_servers)
        return highest_node

    # --- 2. Clock Synchronization (Berkeley Algorithm) ---
    def sync_clocks(self, active_servers):
        print(f"🕰️ [Leader {self.id}] Synchronizing Clocks (Berkeley Algo)...")
        
        # Calculate average time
        all_times = [s.clock for s in active_servers]
        avg_time = sum(all_times) / len(all_times)
        
        # Adjust everyone's clock
        for s in active_servers:
            s.clock = avg_time
        print(f"✅ Clocks synced to average time: {avg_time:.2f}")

    # --- 3. Banking Transaction ---
    def transaction(self, amount, all_servers):
        # Find current leader
        leader = next((s for s in all_servers if s.is_leader and s.alive), None)
        
        if not leader:
            # If no leader, trigger election from current node
            leader = self.elect_leader(all_servers)

        # Process Transaction on Leader
        leader.balance += amount
        leader.clock += 1
        
        # Replicate Data to others (Consistency)
        for s in all_servers:
            if s.alive:
                s.balance = leader.balance
                s.clock = leader.clock
                
        print(f"💰 Transaction Successful. New Global Balance: ${leader.balance}")

# --- SIMULATION ---

# 1. Create 5 Servers (Node 4 is initially leader)
servers = [BankServer(i) for i in range(5)]
servers[4].is_leader = True
print("--- System Started. Leader is Node 4. Balance: $1000 ---")

# 2. Normal Transaction
print("\n--- 1. Normal Transaction (+$500) ---")
servers[0].transaction(500, servers) # Node 0 requests, Leader 4 processes

# 3. CRASH SCENARIO
print("\n--- 2. LEADER CRASHES ---")
servers[4].alive = False # Kill Node 4
print("💥 Node 4 has Crashed!")

# 4. Client tries transaction during crash
print("\n--- 3. Client attempts Transaction (-$200) ---")
# Node 1 receives request, notices leader is dead, starts election
servers[1].transaction(-200, servers)

# 5. Verify Final State
print("\n--- 4. Final System Status ---")
leader = next(s for s in servers if s.is_leader and s.alive)
print(f"Final Leader: Node {leader.id}")
print(f"Final Balance: ${leader.balance} (1000 + 500 - 200 = 1300)")