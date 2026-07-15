# ==========================================
# METHOD: .extend()
# ==========================================

# Definition: Adds the elements of a list (or any iterable) to the end of the current list.
# Unlike append(), it merges the items rather than adding a nested list.

print("--- MERGING TWO LISTS ---")

# Scenario: A store owner combining two different inventory lists
fruits_inventory = ["apple", "banana", "orange"]
vegetables_inventory = ["carrot", "potato"]

print(f"Fruits: {fruits_inventory}") 
# Output: Fruits: ['apple', 'banana', 'orange']

print(f"Vegetables: {vegetables_inventory}") 
# Output: Vegetables: ['carrot', 'potato']

# Merging the vegetables into the fruits list to create a general groceries list
fruits_inventory.extend(vegetables_inventory)

print(f"\nCombined Inventory: {fruits_inventory}") 
# Output: Combined Inventory: ['apple', 'banana', 'orange', 'carrot', 'potato']