import time
# Simulated user database (for demo only)
user_db = {
    "admin": "password123",
    "user1": "letmein",
    "guest": "guest"
}

def login(username, password):
    return user_db.get(username) == password

def simulate_brute_force(username, wordlist):
    print(f"Simulating brute-force attack on username: {username}")
    for password in wordlist:
        if login(username, password):
            print(f"Success! Password found: {password}")
            return True
        print(f"Trying password: {password}")
        time.sleep(0.5)  # Add delay to simulate real attack
    print("No password found in wordlist.")
    return False

# Example wordlist (for demo)
wordlist = ["password", "password123", "letmein", "admin", "guest", "abc123"]

username = input("Enter username to attack (simulated): ")
simulate_brute_force(username, wordlist)
