# ==========================================
# 04 - VARIABLES INTERPOLATION
# ==========================================

# Interpolation is the process of inserting variables into a string.
# Python offers several ways to do this.

name = "Alice"
age = 30

print(f"--- INTERPOLATION METHODS ---")

# 1. f-strings (Modern & Recommended)
# Simply put an 'f' before the quotes and use {variable_name}.
print(f"f-string: Hello, {name}! You are {age} years old.")

# 2. .format() method (Very common in older codebases)
print("format(): Hello, {}! You are {} years old.".format(name, age))

# 3. % operator (Old style - used in C/Java-like contexts)
# %s for strings, %d for integers, %f for floats.
print("operator %: Hello, %s! You are %d years old." % (name, age))

# ------------------------------------------
# ADVANCED INTERPOLATION
# ------------------------------------------

# Dictionary Unpacking with .format()
person = {"name": "Alice", "age": 30}
print("\nDictionary: Hello, {name}! You are {age} years old.".format(**person))

# Math and Formatting inside f-strings
value = 10.2345
print(f"\nNext year, {name} will be {age + 1} years old.")
print(f"Formatted value (2 decimals): ${value:.2f}")