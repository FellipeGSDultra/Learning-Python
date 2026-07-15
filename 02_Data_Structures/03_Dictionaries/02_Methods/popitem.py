# ==========================================
# METHOD: .popitem()
# ==========================================

# Definition: Removes and returns the last inserted key-value pair as a tuple.
# Note: In Python versions before 3.7, popitem() removed a random item. Now it's LIFO (Last-In, First-Out).

print("--- REMOVING THE LAST INSERTED ITEM ---")

# Scenario: A simple "Undo" feature for recent configuration changes
settings = {"theme": "dark", "volume": 50}

# User makes a new change
settings["notifications"] = "muted"
print(f"Settings updated: {settings}")
# Output: Settings updated: {'theme': 'dark', 'volume': 50, 'notifications': 'muted'}

# User clicks "Undo" (We remove the very last change made)
undone_change = settings.popitem()

print(f"Action reversed: Removed {undone_change}")
# Output: Action reversed: Removed ('notifications', 'muted')

print(f"Reverted Settings: {settings}")
# Output: Reverted Settings: {'theme': 'dark', 'volume': 50}