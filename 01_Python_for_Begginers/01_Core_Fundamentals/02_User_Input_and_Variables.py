# ==========================================
# 02 - USER INPUT AND VARIABLES
# ==========================================

# 1. ASKING FOR USER INPUT
# The input() function is used to get data from the user via the console.
# Note: By default, everything captured by input() is treated as a string (text).

name = input("What is your name? ")

# 2. CONCATENATION (Combining strings)
# You can combine variables and text using the "+" operator.
print("Hello, " + name + "!\n")

# You can also use commas "," to separate items in a print statement.
# Python automatically adds a space between items when using a comma.
age = input("What is your age? ")
print("You are", age, "years old.\n")

# 3. STRING FORMATTING
# A more elegant and professional way to combine variables and text is using the .format() method.
# The {} brackets act as placeholders for the variables.
city = input("Where do you live (CITY)? ")
print("You live in {}.\n".format(city))

# Putting it all together:
# You can add multiple variables inside the .format() method in order of display.
print("--- SUMMARY ---")
print("Hello, {}! You are {} years old and you live in {}.".format(name, age, city))

# Note: In newer Python versions, you can also use f-strings (which we will see in the String Manipulation module).