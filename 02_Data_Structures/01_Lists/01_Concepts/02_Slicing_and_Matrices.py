# ==========================================
# 02 - SLICING AND MATRICES
# ==========================================

print("--- 1. SLICING TECHNIQUES ---")
# Syntax: list[start : stop : step]

prices = [10, 20, 30, 40, 50, 60]
print(f"Full price list: {prices}")

# Getting a subset (stop is exclusive)
print(f"Middle prices: {prices[1:4]}") 
# Output: Middle prices: [20, 30, 40]

# From the beginning to index 2
print(f"First three: {prices[:3]}") 
# Output: First three: [10, 20, 30]

# From index 3 to the end
print(f"Last three: {prices[3:]}") 
# Output: Last three: [40, 50, 60]


print("\n--- 2. NESTED LISTS (MATRICES) ---")
# Useful for representing grids, tables, or coordinates.

# A 3x3 matrix (List of lists)
matrix = [
    [1, 2, 3], 
    [4, 5, 6], 
    [7, 8, 9]
]

print(f"Matrix Row 0: {matrix[0]}") # Output: Matrix Row 0: [1, 2, 3]

# Accessing: matrix[row][column]
print(f"Value at Row 1, Col 2: {matrix[1][2]}") 
# Output: Value at Row 1, Col 2: 6