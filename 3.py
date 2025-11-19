import threading
import time
import uuid

class APIKeyManager:
    def __init__(self):
        self.keys = {} 
        self.lock = threading.Lock() # Thread safety

    # --- 1. Create Key (Auto-delete after time) ---
    def create_key(self):
        key = str(uuid.uuid4())[:8]
        
        # Requirement: Key has life of 5 mins (Using 5 seconds for DEMO)
        t = threading.Timer(5.0, self._delete_key, [key])
        t.start()
        
        with self.lock:
            self.keys[key] = {"status": "AVAILABLE", "timer": t}
        
        print(f"[+] Created Key: {key} (Expires in 5s)")
        return key

    def _delete_key(self, key):
        with self.lock:
            if key in self.keys:
                print(f"❌ Key {key} EXPIRED and deleted.")
                del self.keys[key]

    # --- 2. Get Key (Blocks it) ---
    def get_key(self):
        with self.lock:
            for key, data in self.keys.items():
                if data["status"] == "AVAILABLE":
                    data["status"] = "BLOCKED"
                    print(f"🔒 User retrieved Key: {key} (Now BLOCKED)")
                    return key
            print("⚠️ No keys available!")
            return None

    # --- 3. Keep-Alive (Resets Expiry) ---
    def keep_alive(self, key):
        with self.lock:
            if key in self.keys:
                print(f"💓 Keep-Alive received for {key}")
                
                # Cancel old timer
                self.keys[key]["timer"].cancel()
                
                # Start new timer (Reset clock)
                t = threading.Timer(5.0, self._delete_key, [key])
                t.start()
                self.keys[key]["timer"] = t

# --- SIMULATION ---
manager = APIKeyManager()

print("--- START ---")
k1 = manager.create_key()
k2 = manager.create_key()

# 1. User takes a key
manager.get_key() 

# 2. User extends life of k2
time.sleep(2)
manager.keep_alive(k2)

# 3. Wait for k1 to expire
print("--- Waiting 4s... ---")
time.sleep(4)
# k1 should expire (5s passed). k2 is safe (reset).

print("--- Waiting 4s... ---")
time.sleep(4)
# Now k2 should expire.