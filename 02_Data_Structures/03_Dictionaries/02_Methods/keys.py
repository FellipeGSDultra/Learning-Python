# ==========================================
# METHOD: .keys()
# ==========================================

# Definition: Returns a view object containing all the keys in the dictionary.

print("--- EXTRACTING ALL KEYS ---")

# Scenario: Checking what fields were submitted in a registration form
form_data = {"first_name": "Alice", "age": 25, "city": "London"}

# Extracting only the field names (keys)
submitted_fields = form_data.keys()

print(f"The user filled out these fields: {submitted_fields}")
# Output: The user filled out these fields: dict_keys(['first_name', 'age', 'city'])