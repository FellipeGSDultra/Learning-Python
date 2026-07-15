# ==========================================
# 02 - NESTED DICTIONARIES
# ==========================================

# A dictionary can contain other dictionaries. This is called a nested dictionary.
# It is heavily used to represent complex, hierarchical data.

print("--- NESTED DICTIONARIES ---")

# Scenario: A database response containing multiple users
database_response = {
    "user_1": {
        "name": "John Doe",
        "role": "Admin",
        "active": True
    },
    "user_2": {
        "name": "Jane Smith",
        "role": "Developer",
        "active": False
    }
}

# Accessing the entire dictionary of user_1
print(f"User 1 Data: {database_response['user_1']}")
# Output: User 1 Data: {'name': 'John Doe', 'role': 'Admin', 'active': True}

# Drilling down to access a specific nested value
jane_role = database_response['user_2']['role']

print(f"User 2 Role: {jane_role}")
# Output: User 2 Role: Developer