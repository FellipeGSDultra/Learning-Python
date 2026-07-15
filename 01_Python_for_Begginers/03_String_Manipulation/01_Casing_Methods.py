# ==========================================
# 01 - CASING METHODS
# ==========================================

# These methods are used to change the letter case of a string.
# Methods: upper, lower, capitalize, title

course = "PyThOn bEGiNnER"

print(f"Original string: '{course}'\n")

# 1. upper() -> Converts all characters to uppercase
print(f"Uppercase:  {course.upper()}") # Output: 'PYTHON BEGINNER'

# 2. lower() -> Converts all characters to lowercase
print(f"Lowercase:  {course.lower()}") # Output: 'python beginner'

# 3. capitalize() -> Converts only the FIRST character to uppercase
print(f"Capitalize: {course.capitalize()}") # Output: 'Python beginner'

# 4. title() -> Converts the first character of EACH word to uppercase
print(f"Title:      {course.title()}") # Output: 'Python Beginner'