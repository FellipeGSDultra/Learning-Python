# ==========================================
# METHOD: .values()
# ==========================================

# Definition: Returns a view object containing all the values in the dictionary.

print("--- EXTRACTING ALL VALUES ---")

# Scenario: A financial system calculating total monthly expenses
monthly_expenses = {
    "rent": 1200.00,
    "groceries": 450.50,
    "internet": 80.00
}

# We don't care about the names (keys), we just need the numbers (values) to sum them up
amounts = monthly_expenses.values()

print(f"List of amounts to be processed: {amounts}")
# Output: List of amounts to be processed: dict_values([1200.0, 450.5, 80.0])

# Just to show its power in action:
total = sum(amounts)
print(f"Total spent: ${total}")
# Output: Total spent: $1730.5