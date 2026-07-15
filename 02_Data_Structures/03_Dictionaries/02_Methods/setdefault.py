# ==========================================
# METHOD: .setdefault()
# ==========================================

# Definition: Returns the value of a key. If the key does not exist, 
# it inserts the key with the specified default value.

print("--- SETTING DEFAULT VALUES ---")

# Scenario: Assigning a default role to a new user registration if none was provided
new_user = {"name": "Luana", "email": "luana@example.com"}

# Try to get 'role'. If it doesn't exist, set it to 'Student' inside the dictionary
role = new_user.setdefault("role", "Student")

print(f"Assigned Role: {role}")
# Output: Assigned Role: Student

print(f"User Data Updated: {new_user}")
# Output: User Data Updated: {'name': 'Luana', 'email': 'luana@example.com', 'role': 'Student'}