# ==========================================
# 06 - IDENTITY OPERATORS
# ==========================================

# Identity operators are used to compare objects.
# They do not check if they are equal, but if they are actually the SAME object, 
# occupying the SAME memory location.

print("--- IDENTITY OPERATORS ---")

list1 = ["apple", "banana"]
list2 = ["apple", "banana"]
list3 = list1

# 1. is -> Returns True if both variables point to the same object
print("Using 'is':")
print(f"list1 is list3: {list1 is list3}") # True, because list3 is exactly list1
print(f"list1 is list2: {list1 is list2}") # False, different objects in memory (even with same content)

# 2. is not -> Returns True if both variables are not the same object
print("\nUsing 'is not':")
print(f"list1 is not list2: {list1 is not list2}") # True, they are different objects

# Note: If we use '==' it compares the CONTENT, not the memory location
print("\nDifference between '==' and 'is':")
print(f"list1 == list2: {list1 == list2}") # True, because the content is identical