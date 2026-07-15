# ==========================================
# 01 - CREATION AND IMMUTABILITY
# ==========================================

# A tuple is a collection which is ORDERED and UNCHANGEABLE (Immutable).
# They are faster than lists and are used to protect data from being modified.

print("--- 1. CREATING TUPLES ---")

# Using round brackets
fruits = ("apple", "banana", "cherry")
print(f"Fruits: {fruits}") 
# Output: Fruits: ('apple', 'banana', 'cherry')

# Using the tuple() constructor
letters = tuple("Python")
print(f"Letters: {letters}") 
# Output: Letters: ('P', 'y', 't', 'h', 'o', 'n')

# THE SINGLE ITEM TUPLE (Crucial Detail)
# To create a tuple with only one item, you MUST add a comma after the item.
country_tuple = ("Brazil",)
not_a_tuple = ("Brazil") # Without comma, Python evaluates this as a simple String

print(f"With comma: {type(country_tuple)}") 
# Output: With comma: <class 'tuple'>
print(f"Without comma: {type(not_a_tuple)}") 
# Output: Without comma: <class 'str'>


print("\n--- 2. IMMUTABILITY ---")
# Tuples cannot be changed once created.

server_config = ("192.168.1.1", 8080)
print(f"Server IP: {server_config[0]}") 
# Output: Server IP: 192.168.1.1

# If you try to do this: server_config[1] = 9000
# Python will throw a TypeError: 'tuple' object does not support item assignment
print("Note: Tuples cannot be modified (appended, removed, or reassigned).")