# ==========================================
# METHOD: .reverse()
# ==========================================

# Definition: Reverses the current sorting order of the elements.
# Note: It does not sort alphabetically, it just flips the list backwards.

print("--- REVERSING A LIST ---")

# Scenario: A timeline of events in chronological order
timeline = ["Event 1 (2020)", "Event 2 (2022)", "Event 3 (2024)"]
print(f"Chronological order: {timeline}")
# Output: Chronological order: ['Event 1 (2020)', 'Event 2 (2022)', 'Event 3 (2024)']

# Flipping to show the most recent first
timeline.reverse()

print(f"Reversed timeline: {timeline}")
# Output: Reversed timeline: ['Event 3 (2024)', 'Event 2 (2022)', 'Event 1 (2020)']