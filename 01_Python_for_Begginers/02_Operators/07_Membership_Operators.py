# ==========================================
# 07 - MEMBERSHIP OPERATORS
# ==========================================

# Membership operators are used to test if a sequence is presented in an object.
# Very useful for strings, lists, tuples, and dictionaries.

print("--- MEMBERSHIP OPERATORS ---")

course = "Python Beginner"
vowels = ['a', 'e', 'i', 'o', 'u']

# 1. in -> Returns True if a sequence with the specified value is present
print("Using 'in':")
print(f"Is 'Python' in '{course}'? {'Python' in course}")
print(f"Is 'a' a vowel? {'a' in vowels}")

# 2. not in -> Returns True if a sequence with the specified value is NOT present
print("\nUsing 'not in':")
print(f"Is 'Java' not in '{course}'? {'Java' not in course}")
print(f"Is 'z' not in the vowels list? {'z' not in vowels}")