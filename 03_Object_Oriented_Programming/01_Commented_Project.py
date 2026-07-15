# The general use of the Python programming language has already...
# ... been understood in the previous sections.

# Therefore, in this section, the comments will be directed towards...
# ... object-oriented programming (OOP) concepts, which are... 
# ...fundamental to Python.

# Project: Bicycle Shop Sales Record Program.

# Explanation: Develop a program that provides the model, year...
# ... and price of a bicycle sold. Additionally, bicicle behavior...
# ... will be added: Honking, Stopping and Accelerating.

# Step 1: Define the Bicycle class.
class Bicycle:
 # The word "class" is used to define a new class in Python.
 # Syntax - "class name_class:"

    # Step 2: Define the __init__ method.
    def __init__(self, model, year, price):
     # The "def" is used to define a function or method in Python.   
     # The __init__ method is a special method in Python classes...
     # ... that is called when an object is created from the class.
     # It initializes the object's attributes with the provided values.
     # Syntax - "def __init__(self, parameter1, parameter2... parameterN):"

        self.model = model
        self.year = year
        self.price = price
     # The "self" keyword refers to the instance of the class...
     # ... and allows us to access its attributes and methods.

    # Step 3: Define the behavior methods.

    def honk(self):
     # This method simulates the honking behavior of the bicycle.
        print("Honking! Beep beep!")

    def stop(self):
        # This method simulates the stopping behavior of the bicycle.
            print("The bicycle has stopped.")

    def accelerate(self):
        # This method simulates the accelerating behavior of the bicycle.
        print("The bicycle is accelerating.")



# Step 4: The first Instance of the Bicycle class.

bicycle1 = Bicycle("Mountain Bike", 2020, 500)
# Here, we create an instance of the Bicycle class named "bicycle1".

# Step 5: Calling the methods of the bicycle1 instance.

bicycle1.honk() # This will call the honk method and print "Honking! Beep beep!"
bicycle1.stop() # This will call the stop method and print "The bicycle has stopped
bicycle1.accelerate() # This will call the accelerate method and print "The bicycle is accelerating."

# You can use "bicycle1.honk()", or "Bicycle.honk(bicycle1)".
# Is the same, but the first one is more common and easier to read.

# Acessing the attributes of the bicycle1 instance.

print(f"Model: {bicycle1.model}, Year: {bicycle1.year}, Price: ${bicycle1.price}")
# This will print the model, year and price of the bicycle1 instance.