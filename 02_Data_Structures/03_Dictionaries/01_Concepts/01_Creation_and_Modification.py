# ==========================================
# 01 - CREATION AND MODIFICATION
# ==========================================

# A dictionary is a collection which is unordered, changeable, and indexed.
# It stores data in key-value pairs, exactly like a JSON file in APIs.
# Keys MUST be unique and immutable (like strings or numbers).

print("--- 1. CREATING DICTIONARIES ---")

# Using curly brackets (Most common way)
user = {"name": "John", "age": 30}
print(f"User created with brackets: {user}")
# Output: User created with brackets: {'name': 'John', 'age': 30}

# Using the dict() constructor
user_alt = dict(name="Jane", age=25)
print(f"User created with constructor: {user_alt}")
# Output: User created with constructor: {'name': 'Jane', 'age': 25}


print("\n--- 2. ACCESSING ITEMS ---")
# You access values by referencing their key name inside square brackets.
print(f"User Name: {user['name']}")
# Output: User Name: John


print("\n--- 3. ADDING AND CHANGING ITEMS ---")

# Adding a new key-value pair
user["telephone"] = "11911111111"
print(f"After adding phone: {user}")
# Output: After adding phone: {'name': 'John', 'age': 30, 'telephone': '11911111111'}

# Changing the value of an existing key
user["age"] = 31
print(f"After updating age: {user}")
# Output: After updating age: {'name': 'John', 'age': 31, 'telephone': '11911111111'}