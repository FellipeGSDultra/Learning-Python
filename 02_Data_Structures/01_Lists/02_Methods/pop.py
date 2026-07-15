# ==========================================
# METHOD: .pop()
# ==========================================

# Definition: Removes the item at the specified index AND returns it.
# Note: If no index is specified, it removes and returns the LAST item.

print("--- REMOVING AN ITEM BY INDEX ---")

# Scenario: A browser history acting as a stack (Last In, First Out)
browser_history = ["home_page", "about_us", "contact_page"]
print(f"Current history: {browser_history}") 
# Output: Current history: ['home_page', 'about_us', 'contact_page']

# User clicks "Back" button, so we remove the last page visited
last_page = browser_history.pop()

print(f"Page removed (User left): {last_page}") 
# Output: Page removed (User left): contact_page

print(f"History after pop: {browser_history}") 
# Output: History after pop: ['home_page', 'about_us']


print("\n--- POP WITH SPECIFIC INDEX ---")
# Removing the very first item (index 0)
first_page = browser_history.pop(0)
print(f"Removed first page: {first_page}") 
# Output: Removed first page: home_page