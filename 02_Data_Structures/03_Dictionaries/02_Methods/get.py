# ==========================================
# METHOD: .get()
# ==========================================

# Definition: Returns the value of the specified key safely.
# If the key doesn't exist, it returns None (or a default value) instead of crashing.

print("--- SAFELY ACCESSING DATA ---")

# Scenario: Fetching user profile data from an API
user_profile = {"username": "admin", "email": "admin@server.com"}
print(f"Profile: {user_profile}")
# Output: Profile: {'username': 'admin', 'email': 'admin@server.com'}

# 1. Normal access (Dangerous if key doesn't exist)
print(f"Username: {user_profile['username']}")
# Output: Username: admin

# 2. Safe access with .get()
phone = user_profile.get("phone")
print(f"Phone (Not found): {phone}")
# Output: Phone (Not found): None

# 3. Safe access with a custom default message
role = user_profile.get("role", "Standard User")
print(f"Assigned Role: {role}")
# Output: Assigned Role: Standard User