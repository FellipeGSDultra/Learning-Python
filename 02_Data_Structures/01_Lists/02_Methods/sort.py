# ==========================================
# METHOD: .sort()
# ==========================================

# Definition: Sorts the list ascending by default. Modifies the original list.

print("--- SORTING A LIST ---")

# Scenario: Sorting a list of product prices
prices = [45.99, 10.50, 99.90, 5.00, 20.00]
print(f"Original prices: {prices}")
# Output: Original prices: [45.99, 10.5, 99.9, 5.0, 20.0]

# Sorting from lowest to highest
prices.sort()
print(f"Prices sorted (Ascending): {prices}")
# Output: Prices sorted (Ascending): [5.0, 10.5, 20.0, 45.99, 99.9]

# Sorting from highest to lowest (Descending)
prices.sort(reverse=True)
print(f"Prices sorted (Descending): {prices}")
# Output: Prices sorted (Descending): [99.9, 45.99, 20.0, 10.5, 5.0]