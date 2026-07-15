# ==========================================
# METHOD: .index()
# ==========================================

# Definition: Returns the index of the FIRST item with the specified value.

print("--- FINDING THE POSITION OF AN ITEM ---")

# Scenario: A race where we want to know the finishing position of a runner
race_results = ["Alice", "Bob", "Charlie", "David"]
print(f"Race Results: {race_results}")
# Output: Race Results: ['Alice', 'Bob', 'Charlie', 'David']

# Finding Bob's position (Remember: index starts at 0!)
bob_position = race_results.index("Bob")

print(f"Bob finished at index: {bob_position}")
# Output: Bob finished at index: 1