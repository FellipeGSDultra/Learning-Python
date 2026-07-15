# ==========================================
# METHOD: .append()
# ==========================================

# Definition: Adds a single item to the end of the list.

print("--- ADDING AN ITEM TO A SHOPPING LIST ---")

shopping_list = ["apples", "bananas", "milk"]
print(f"Current list: {shopping_list}") 
# Output: Current list: ['apples', 'bananas', 'milk']

# Adding a new item to the very end of the list
new_item = "bread"
shopping_list.append(new_item)

print(f"List after append: {shopping_list}") 
# Output: List after append: ['apples', 'bananas', 'milk', 'bread']