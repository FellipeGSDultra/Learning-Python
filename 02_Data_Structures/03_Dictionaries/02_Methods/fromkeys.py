# ==========================================
# METHOD: .fromkeys()
# ==========================================

# Definition: Returns a dictionary with the specified keys and the specified value.

print("--- CREATING A DICTIONARY FROM KEYS ---")

# Scenario: Initializing an attendance sheet for a bootcamp class where everyone starts as "Absent"
students = ["Alice", "Bob", "Charlie"]

# Create a dict using the list as keys, and "Absent" as the default value for all
attendance = dict.fromkeys(students, "Absent")

print(f"Initial Attendance Sheet: {attendance}")
# Output: Initial Attendance Sheet: {'Alice': 'Absent', 'Bob': 'Absent', 'Charlie': 'Absent'}