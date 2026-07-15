# ==========================================
# 01 - CREATION AND ACCESS
# ==========================================

# A list is an ordered and mutable collection.
# It can store different types of data at once.

print("--- 1. CREATING LISTS ---")

# Using square brackets (The most common way)
fruits = ["apple", "banana", "cherry"]
print(f"List of fruits: {fruits}") 
# Output: List of fruits: ['apple', 'banana', 'cherry']

# Using the list() constructor with a string
letters = list("Python")
print(f"Letters list: {letters}") 
# Output: Letters list: ['P', 'y', 't', 'h', 'o', 'n']

# Using list() with a range of numbers
numbers = list(range(1, 6))
print(f"Numbers 1-5: {numbers}") 
# Output: Numbers 1-5: [1, 2, 3, 4, 5]


print("\n--- 2. INDEXING AND MUTABILITY ---")

# Accessing by index (Starts at 0)
print(f"First fruit: {fruits[0]}") # Output: First fruit: apple

# Negative indexing (Starts from the end)
print(f"Last fruit: {fruits[-1]}") # Output: Last fruit: cherry

# Lists are MUTABLE: you can change an item directly
fruits[1] = "blackberry"
print(f"Updated list: {fruits}") 
# Output: Updated list: ['apple', 'blackberry', 'cherry']