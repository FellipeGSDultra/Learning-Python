# ==========================================
# 03 - LOGICAL OPERATORS
# ==========================================

# Logical operators are used to combine multiple conditional statements.

age = 25
has_license = True

print(f"--- LOGICAL OPERATIONS ---")
print(f"User Profile -> Age: {age} | Has License: {has_license}\n")

# 1. AND -> Returns True if BOTH statements are true
# Scenario: To drive, you must be 18 or older AND have a license.
can_drive = (age >= 18) and (has_license == True)
print(f"AND operator (can drive?): {can_drive}")

# 2. OR -> Returns True if AT LEAST ONE of the statements is true
# Scenario: You get a discount if you are a teenager OR a senior citizen.
is_teenager = (age >= 13) and (age <= 19)
is_senior = (age >= 65)
has_discount = is_teenager or is_senior
print(f"OR operator (has discount?): {has_discount}")

# 3. NOT -> Reverses the result (returns False if the result is true, and vice-versa)
# Scenario: Checking if a user is NOT banned from a system.
is_banned = False
can_login = not is_banned
print(f"NOT operator (can login?): {can_login}")