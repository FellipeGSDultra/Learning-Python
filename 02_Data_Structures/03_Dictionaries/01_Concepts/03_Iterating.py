# ==========================================
# 03 - ITERATING THROUGH A DICTIONARY
# ==========================================

print("--- ITERATING OVER DICTIONARIES ---")

system_config = {
    "host": "localhost",
    "port": 8080,
    "debug": True
}

# 1. Iterating through keys only (Default behavior)
print("Keys:")
for key in system_config:
    print(f"- {key}")
# Output: 
# - host
# - port
# - debug

# 2. Iterating through values only (Using .values() - we'll cover this method later)
print("\nValues:")
for value in system_config.values():
    print(f"- {value}")
# Output: 
# - localhost
# - 8080
# - True

# 3. Iterating through both (Using .items())
# This is the most common and useful way in backend development.
print("\nKey and Value pairs:")
for key, value in system_config.items():
    print(f"Configuration [{key}] is set to: {value}")
# Output:
# Configuration [host] is set to: localhost
# Configuration [port] is set to: 8080
# Configuration [debug] is set to: True