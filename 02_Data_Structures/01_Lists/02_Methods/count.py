# ==========================================
# METHOD: .count()
# ==========================================

# Definition: Returns the number of elements with the specified value.

print("--- COUNTING OCCURRENCES ---")

# Scenario: Counting votes in an election
votes = ["Option A", "Option B", "Option A", "Option A", "Option C", "Option B"]
print(f"All votes: {votes}")
# Output: All votes: ['Option A', 'Option B', 'Option A', 'Option A', 'Option C', 'Option B']

# Counting how many votes "Option A" received
total_a = votes.count("Option A")

print(f"Total votes for Option A: {total_a}")
# Output: Total votes for Option A: 3