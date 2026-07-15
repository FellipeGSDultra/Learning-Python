# ==========================================
# 03 - MODIFYING AND ALIGNING METHODS
# ==========================================

# Methods : replace, split, join, center

course = "Python Beginner"

print(f"Target string: '{course}'\n")

# 1. replace() -> Replaces a specific phrase with another
print(f"Replace: {course.replace('Beginner', 'Advanced')}") # Output: 'Python Advanced' 

# 2. split() -> Splits the string into a list based on a separator (default is space)
print(f"Split:   {course.split()}") # Output: ['Python', 'Beginner']

# 3. join() -> Joins elements of an iterable into a single string
print(f"Join:    {'.'.join(course)}") # Output: 'P.y.t.h.o.n. .B.e.g.i.n.n.e.r'

# 4. center() -> Centers the string using a specified character
print(f"Center:  {course.center(20, '-')}") # Output: '---Python Beginner---'