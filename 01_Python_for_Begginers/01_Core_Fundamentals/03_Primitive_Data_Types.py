# ==========================================
# 03 - PRIMITIVE DATA TYPES
# ==========================================

# In Python, there are several primitive data types, including:
# - str: for strings (text)
# - int: for integers (whole numbers)
# - float: for floating-point numbers (decimal numbers)
# - bool: for boolean values (True or False)

# ------------------------------------------
# 1. UNDERSTANDING TYPES AND CONVERSION
# ------------------------------------------
# By default, the input() function ALWAYS returns a string (str).
# If you need a number for math operations, you must convert it.

# Let's define two variables to see the difference:
value_not_defined = input('Enter any number (Stored as String): ')
value_defined = int(input('Enter any number (Converted to Integer): '))

# The type() function is used to check the exact data type of a variable.
print("\n--- TYPE CHECKING ---")
print("Variable 1: {} | Type: {}".format(value_not_defined, type(value_not_defined)))
print("Variable 2: {} | Type: {}".format(value_defined, type(value_defined)))

input('\nPress Enter to proceed to String validation methods...\n')

# ------------------------------------------
# 2. STRING VALIDATION METHODS
# ------------------------------------------
# When a variable is a string, you can test its content using ".is..." methods.
# These methods return a Boolean (True or False).

print("--- DATA ANALYZER PROGRAM ---")
user_data = input('Type absolutely anything (numbers, letters, spaces): ')

# Testing the input characteristics:
print('\n--- RESULTS ---')
print('Primitive type:     {}'.format(type(user_data)))
print('Only spaces?        {}'.format(user_data.isspace()))
print('Is it a number?     {}'.format(user_data.isnumeric()))
print('Is it alphabetic?   {}'.format(user_data.isalpha()))
print('Is it alphanumeric? {}'.format(user_data.isalnum())) # Letters and numbers (no special characters/spaces)
print('Is it in uppercase? {}'.format(user_data.isupper()))
print('Is it in lowercase? {}'.format(user_data.islower()))
print('Is it capitalized?  {}'.format(user_data.istitle())) # First letter uppercase

# Note: This kind of validation is heavily used in backend development 
# to ensure the user is sending the correct type of data to a database.