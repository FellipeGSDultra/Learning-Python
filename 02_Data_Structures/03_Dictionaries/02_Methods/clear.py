# ==========================================
# METHOD: .clear()
# ==========================================

# Definition: Removes all elements from the dictionary.

print("--- CLEARING A DICTIONARY ---")

# Scenario: Emptying a user's session data when they log out
session_data = {"user_id": 105, "token": "xyz123", "cart_items": 4}
print(f"Active Session: {session_data}")
# Output: Active Session: {'user_id': 105, 'token': 'xyz123', 'cart_items': 4}

# User clicks "Logout"
session_data.clear()

print(f"Session after logout: {session_data}")
# Output: Session after logout: {}