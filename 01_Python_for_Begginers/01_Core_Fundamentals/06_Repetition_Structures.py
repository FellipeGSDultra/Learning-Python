# ==========================================
# 06 - REPETITION STRUCTURES (LOOPS)
# ==========================================

# Repetition structures are used to repeat a block of code multiple times.
# They are essential for iterating over data, automating tasks, and creating menus.

# ------------------------------------------
# 1. THE "FOR" LOOP AND STRINGS
# ------------------------------------------
# The "for" statement is used to iterate over a sequence (like a string, list, or tuple).

print("--- VOWEL CHECKER ---")
word = input('Enter a word: ').upper()
vowels = 'AEIOU'

print("\nResults:")
for letter in word:
    if letter in vowels:
        print(f'-> The letter {letter} is a vowel.')
# The "else" statement can be used with a "for" loop to execute a block of code
# AFTER the loop has successfully finished iterating over the sequence.
else:
    print('-> Loop finished. No more letters to check.\n')

# ------------------------------------------
# 2. THE "RANGE" FUNCTION
# ------------------------------------------
# The range() function generates a sequence of numbers. 
# It is heavily used with "for" loops.

print("--- RANGE FUNCTION EXAMPLES ---")

print("range(5) -> Stops at 4:")
for i in range(5): # Generates 0 to 4
    print(i, end=" ") # "end" prevents the print from breaking to a new line
print("\n")

print("range(2, 7) -> Starts at 2, stops at 6:")
for i in range(2, 7): # Generates 2 to 6
    print(i, end=" ")
print("\n")

print("range(0, 10, 2) -> Starts at 0, stops at 9, steps by 2:")
for i in range(0, 10, 2): # Generates 0, 2, 4, 6, 8
    print(i, end=" ")
print("\n\n")

# ------------------------------------------
# 3. THE "WHILE" LOOP
# ------------------------------------------
# The "while" loop executes a block of code AS LONG AS the condition remains TRUE.
# It is perfect for creating interactive menus or running background continuous processes.

print("--- INTERACTIVE MENU ---")
option = -1

while option != 0:
    print("\nMain Menu:")
    print("1 - Greet the system")
    print("2 - Show a secret message (Tests 'continue')")
    print("0 - Exit program (Tests 'break')")

    option = int(input("\nChoose an option: "))

    if option == 1:
        print("-> Hello! Welcome to the loop.")
    elif option == 2:
        print("-> You found the secret message!")
        # 'continue' skips the rest of the current loop iteration and starts the next one
        continue 
    elif option == 0:
        print("-> Exiting the program. Goodbye!")
        # 'break' stops the loop immediately, even if the condition is still true
        break
    else:
        print("-> Invalid option. Please try again.")