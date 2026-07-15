# ==========================================
# METHOD: .insert()
# ==========================================

# Definition: Inserts an item at a specified index.
# Syntax: list.insert(index, element)

print("--- INSERTING AN ITEM IN A SPECIFIC POSITION ---")

# Scenario: A ranking of top-selling fruits in a store
top_fruits = ["banana", "apple", "grape"]
print(f"Current Top 3: {top_fruits}") 
# Output: Current Top 3: ['banana', 'apple', 'grape']

# Mango suddenly becomes the most popular, so we insert it at the very top (index 0)
new_bestseller = "mango"
top_fruits.insert(0, new_bestseller)

print(f"New Ranking: {top_fruits}") 
# Output: New Ranking: ['mango', 'banana', 'apple', 'grape']