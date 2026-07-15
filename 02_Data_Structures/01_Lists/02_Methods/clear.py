# ==========================================
# METHOD: .clear()
# ==========================================

# Definition: Removes ALL items from the list, leaving it empty [].

print("--- EMPTYING A LIST ---")

# Scenario: A user completes a checkout, so we need to empty their shopping cart
shopping_cart = ["laptop", "mouse", "keyboard"]
print(f"Cart before checkout: {shopping_cart}") 
# Output: Cart before checkout: ['laptop', 'mouse', 'keyboard']

# Processing payment...
# Payment successful! Now clear the cart.
shopping_cart.clear()

print(f"Cart after checkout: {shopping_cart}") 
# Output: Cart after checkout: []