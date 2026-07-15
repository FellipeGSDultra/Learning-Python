# ==========================================
# METHOD: .pop()
# ==========================================

# Definition: Removes the item with the specified key and returns its value.

print("--- REMOVING A SPECIFIC KEY ---")

# Scenario: A task management system assigning a ticket to a worker
pending_tickets = {"ticket_1": "Fix login bug", "ticket_2": "Update logo"}
print(f"Pending: {pending_tickets}")
# Output: Pending: {'ticket_1': 'Fix login bug', 'ticket_2': 'Update logo'}

# A dev takes ticket_1. We remove it from 'pending' and store it in 'current_task'
current_task = pending_tickets.pop("ticket_1")

print(f"Dev is now working on: {current_task}")
# Output: Dev is now working on: Fix login bug

print(f"Remaining tickets: {pending_tickets}")
# Output: Remaining tickets: {'ticket_2': 'Update logo'}