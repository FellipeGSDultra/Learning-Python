# ==========================================
# 04 - INDENTATION AND BLOCKS OF CODE
# ==========================================

# In many programming languages, blocks of code are defined by curly braces {}.
# In Python, INDENTATION (spaces or tabs at the beginning of a line)
# is strictly used to define where a block of code starts and ends.

# Without proper indentation, the code will crash and return an "IndentationError".

# ------------------------------------------
# 1. UNDERSTANDING BLOCKS
# ------------------------------------------
# Here is a preview of a function (using 'def').
# We will study functions in depth later, but let's use it to see indentation in action.

def withdraw(amount):
    # This is the FIRST level of indentation (inside the function)
    balance = 1000.00
    print(f"\n--- Attempting to withdraw: ${amount} ---")

    if balance >= amount:
        # This is the SECOND level of indentation (inside the 'if' statement)
        print('-> Withdrawal successful!')
        print('-> This will ONLY print if the "if" condition is TRUE.')
        # End of the 'if' block

    # Back to the FIRST level of indentation
    print('-> This print belongs to the function, but it is OUTSIDE the "if" block.')
    print('-> It will execute regardless of the condition.')
    # End of the function block

# ------------------------------------------
# 2. TESTING THE CODE
# ------------------------------------------
# No indentation here, meaning we are at the main/global level of the script.

# Scenario 1: The "if" condition is TRUE (100 is less than or equal to 1000)
withdraw(100)

# Scenario 2: The "if" condition is FALSE (1500 is greater than 1000)
withdraw(1500)

# Notice how the indentation tells Python exactly which print statements 
# belong to the 'if' block and which belong to the main function block.