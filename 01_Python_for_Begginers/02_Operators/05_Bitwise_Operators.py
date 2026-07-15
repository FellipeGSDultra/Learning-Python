# ==========================================
# 05 - BITWISE OPERATORS
# ==========================================

# Bitwise operators are used to compare (binary) numbers.
# They are more advanced and usually used in low-level programming.

# Binary representation:
# 5 is 0101
# 3 is 0011

a = 5
b = 3

print("--- BITWISE OPERATORS ---")
print(f"a = {a} (Binary: {bin(a)})")
print(f"b = {b} (Binary: {bin(b)})\n")

# 1. AND (&) -> Sets each bit to 1 if both bits are 1
print(f"a & b  : {a & b}  -> (Binary: {bin(a & b)})")

# 2. OR (|) -> Sets each bit to 1 if one of two bits is 1
print(f"a | b  : {a | b}  -> (Binary: {bin(a | b)})")

# 3. XOR (^) -> Sets each bit to 1 if only one of two bits is 1
print(f"a ^ b  : {a ^ b}  -> (Binary: {bin(a ^ b)})")