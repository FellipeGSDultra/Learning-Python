# ==========================================
# 02 - SLICING AND MATRICES (NESTED TUPLES)
# ==========================================

print("--- 1. SLICING TUPLES ---")

# Syntax: tuple[start:stop:step]
# Remember: The 'stop' index is exclusive.

months = ("Jan", "Feb", "Mar", "Apr", "May")
print(f"All months: {months}")

# Slicing from index 1 to 3 (Feb, Mar)
print(f"Spring months: {months[1:3]}") 
# Output: Spring months: ('Feb', 'Mar')

# From the beginning to index 2
print(f"First two: {months[:2]}") 
# Output: First two: ('Jan', 'Feb')

# From index 2 to the end
print(f"Last three: {months[2:]}") 
# Output: Last three: ('Mar', 'Apr', 'May')


print("\n--- 2. NESTED TUPLES (MATRICES) ---")
# A tuple of tuples is useful for fixed coordinates or permanent lookup tables.

coordinates = (
    (10.5, 20.1),
    (30.2, 40.8),
    (50.0, 60.5)
)

print(f"Full Map Coordinates: {coordinates}")
print(f"Point 1: {coordinates[0]}") 
# Output: Point 1: (10.5, 20.1)

print(f"Point 2, Y-axis (Row 1, Col 1): {coordinates[1][1]}") 
# Output: Point 2, Y-axis (Row 1, Col 1): 40.8