# ==========================================
# 05 - CONDITIONAL STRUCTURES
# ==========================================

# Conditional structures allow your program to make decisions based on certain conditions.

# ------------------------------------------
# 1. IF, ELIF, AND ELSE STATEMENTS
# ------------------------------------------
# - "if": Tests a condition. If TRUE, executes a block of code.
# - "elif" (else if): Tests another condition if the previous one was FALSE.
# - "else": Executes a block of code if ALL previous conditions were FALSE.

print("--- BANK WITHDRAWAL SYSTEM ---")
balance = 2000.00
print(f"Current Balance: ${balance:.2f}")

withdrawal_amount = float(input('Enter the withdrawal amount: '))

if balance > withdrawal_amount:
    print('-> Withdrawal successful!')
elif withdrawal_amount == balance:
    print('-> Withdrawal successful! Your balance is now zero.')
else:
    print('-> Transaction denied: Insufficient balance.')

input('\nPress Enter to see Nested If statements...\n')

# ------------------------------------------
# 2. NESTED IF STATEMENTS
# ------------------------------------------
# You can place an "if" statement inside another "if" statement.
# This is useful for checking secondary conditions.

print("--- NESTED CONDITIONS ---")
balance = 2000.00 # Resetting balance for the example
withdrawal_amount = float(input('Enter another withdrawal amount: '))

if balance >= withdrawal_amount:
    print('-> Withdrawal successful!')
    
    # This inner "if" only runs if the outer "if" is TRUE
    if (balance - withdrawal_amount) < 100:
        print('-> WARNING: Your balance is now below $100.00.')
else:
    print('-> Insufficient balance.')

input('\nPress Enter to see Ternary Operators...\n')

# ------------------------------------------
# 3. TERNARY IF STATEMENT (Conditional Expression)
# ------------------------------------------
# A one-line if statement, very useful for simple variable assignments.

print("--- VOTING ELIGIBILITY ---")
age = int(input('Enter your age: '))

# Syntax: [Value_if_true] if [Condition] else [Value_if_false]
status = 'CAN' if age >= 18 else 'CANNOT'

print(f'Because you are {age}, you {status} vote.')

# The "f" before the string is called an f-string. 
# It allows us to insert variables directly inside the text using {}.