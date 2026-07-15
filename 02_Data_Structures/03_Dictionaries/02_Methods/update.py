# ==========================================
# METHOD: .update()
# ==========================================

# Definition: Updates the dictionary with elements from another dictionary object 
# or from an iterable of key/value pairs.

print("--- UPDATING A DICTIONARY ---")

# Scenario: A user updating their profile settings
user_profile = {"username": "fellipe", "theme": "light"}
print(f"Original Profile: {user_profile}")
# Output: Original Profile: {'username': 'fellipe', 'theme': 'light'}

# New data coming from a settings form (frontend)
new_settings = {"theme": "dark", "language": "pt-BR"}

# Applying the updates (Theme will change, language will be added)
user_profile.update(new_settings)

print(f"Updated Profile: {user_profile}")
# Output: Updated Profile: {'username': 'fellipe', 'theme': 'dark', 'language': 'pt-BR'}