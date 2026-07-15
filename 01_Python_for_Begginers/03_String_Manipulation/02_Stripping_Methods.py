# ==========================================
# 02 - STRIPPING METHODS
# ==========================================

# These methods are used to remove leading (start) and trailing (end) whitespace.
# Methods: strip, lstrip, rstrip

course = "   Python Beginner   "

print(f"Original string: '{course}' (Length: {len(course)})")

# 1. strip() -> Removes whitespace from BOTH ends
print(f"Strip:  '{course.strip()}'") # Output: 'Python Beginner' (Length: 16) - Note: The length is reduced by 6 characters (3 from the left and 3 from the right)

# 2. lstrip() -> Removes leading (LEFT) whitespace
print(f"Lstrip: '{course.lstrip()}'") # Output: 'Python Beginner   ' (Length: 19) - Note: The length is reduced by 3 characters from the left, but the right whitespace remains

# 3. rstrip() -> Removes trailing (RIGHT) whitespace
print(f"Rstrip: '{course.rstrip()}'") # Output: '   Python Beginner' (Length: 19) - Note: The length is reduced by 3 characters from the right, but the left whitespace remains