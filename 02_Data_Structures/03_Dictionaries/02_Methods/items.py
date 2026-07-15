# ==========================================
# METHOD: .items()
# ==========================================

# Definition: Returns a view object containing tuples of (key, value) pairs.

print("--- EXTRACTING BOTH KEYS AND VALUES ---")

# Scenario: Displaying product specs on an e-commerce page
laptop_specs = {"processor": "Ryzen 7", "ram": "16GB", "storage": "512GB SSD"}

# Extracting the pairs
specs_pairs = laptop_specs.items()
print(f"Raw items: {specs_pairs}")
# Output: Raw items: dict_items([('processor', 'Ryzen 7'), ('ram', '16GB'), ('storage', '512GB SSD')])

# Usually used directly in a for loop to display data beautifully:
print("\nFormatted Specifications:")
for spec_name, spec_value in laptop_specs.items():
    print(f"- {spec_name.capitalize()}: {spec_value}")
# Output:
# - Processor: Ryzen 7
# - Ram: 16GB
# - Storage: 512GB SSD