# ==========================================
# 05 - STRING SLICING
# ==========================================

# Syntax: string[start : stop : step]
# - start: Initial index (inclusive). Default is 0.
# - stop: Final index (exclusive). Default is string length.
# - step: The interval between characters. Default is 1.

name = 'Neymar Junior'

print(f"Target string: '{name}'\n")

# 1. Basic Slicing (start:stop)
print(f"First name:    {name[0:6]}") # Output: Neymar

# 2. Slicing until the end
print(f"Last name:     {name[7:]}")  # Output: Junior

# 3. Step Slicing
# Takes every second character
print(f"Step slicing:  {name[::2]}")  # Output: NyaJno

# 4. Reversing a string (Common interview question!)
print(f"Inverted name: {name[::-1]}") # Output: roinuJ ramyeN