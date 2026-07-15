# ==========================================
# 03 - TUPLE UNPACKING
# ==========================================

# Unpacking allows you to extract tuple values directly into separate variables.

print("--- 1. BASIC UNPACKING ---")

# Scenario: A function in the backend returns a user's data as a tuple
user_data = ("Fellipe", 20, "Developer")

# Instead of accessing by index (user_data[0], user_data[1]), we UNPACK:
name, age, profession = user_data

print(f"Name: {name}")       # Output: Name: Fellipe
print(f"Age: {age}")         # Output: Age: 20
print(f"Role: {profession}") # Output: Role: Developer


print("\n--- 2. UNPACKING WITH ASTERISK (*) ---")
# If the number of variables is less than the number of values, 
# you can add an * to the variable name and the values will be assigned to it as a list.

db_record = ("ID_001", "Active", "log1", "log2", "log3")

# We want the ID and Status, and we pack the rest into 'history'
user_id, status, *history = db_record

print(f"User ID: {user_id}") 
# Output: User ID: ID_001
print(f"Status: {status}")   
# Output: Status: Active
print(f"History (List): {history}") 
# Output: History (List): ['log1', 'log2', 'log3']