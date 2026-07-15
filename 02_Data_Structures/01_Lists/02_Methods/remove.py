# ==========================================
# METHOD: .remove()
# ==========================================

# Definition: Removes the FIRST item with the specified value.
# Note: If the item doesn't exist, it will raise a ValueError.

print("--- REMOVING AN ITEM BY VALUE ---")

# Scenario: A store removing an out-of-stock item from the display list
available_fruits = ["apple", "banana", "mango", "banana", "kiwi"]
print(f"Initial stock: {available_fruits}") 
# Output: Initial stock: ['apple', 'banana', 'mango', 'banana', 'kiwi']

# Removing 'banana'. Notice it only removes the FIRST occurrence!
available_fruits.remove("banana")

print(f"Stock after remove: {available_fruits}") 
# Output: Stock after remove: ['apple', 'mango', 'banana', 'kiwi']