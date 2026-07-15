# ==========================================
# 03 - LOOPS AND LIST COMPREHENSION
# ==========================================

print("--- 1. ITERATING WITH LOOPS ---")

stores = ["Store A", "Store B", "Store C"]

# Standard for loop
for s in stores:
    print(f"Checking inventory for: {s}")
# Output: Checking inventory for: Store A (and so on...)

# Using enumerate() to get both index and value
print("\nUsing enumerate:")
for index, name in enumerate(stores):
    print(f"Rank {index + 1}: {name}")
# Output: Rank 1: Store A | Rank 2: Store B...


print("\n--- 2. LIST COMPREHENSION ---")
# A concise way to create/filter lists in a single line.

all_numbers = [1, 5, 8, 10, 15, 20]

# Scenario: We only want numbers greater than 9
filtered = [n for n in all_numbers if n > 9]

print(f"Original numbers: {all_numbers}")
print(f"Numbers > 9: {filtered}") 
# Output: Numbers > 9: [10, 15, 20]

# The len() function checks the total count
print(f"Total items found: {len(filtered)}") 
# Output: Total items found: 3