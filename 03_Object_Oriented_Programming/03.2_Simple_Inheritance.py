#EXAMPLES

# Simple Inheritance

# In this example, we have a parent class called "Vehicle"
# And the childs classes are "Motorcycle", "Car" and "Truck".

class Vehicle:
    def __init__(self, collor, tag, number_wheels):
        self.collor = collor
        self.tag = tag
        self.number_wheels = number_wheels

    def start_engine(self):
        print("The engine has started.")

class Motorcycle(Vehicle):
    pass

class Car(Vehicle):
    pass

class Truck(Vehicle):
    pass

# Creating instances of the child classes.

motorcycle1 = Motorcycle("Red", "ABC123", 2)
car1 = Car("Blue", "XYZ789", 4)
truck1 = Truck("White", "LMN456", 6)

# Calling the start_engine method of the child classes.

motorcycle1.start_engine() # This will call the start_engine method of the Vehicle class and print "The engine has started."
car1.start_engine() # This will call the start_engine method of the Vehicle class and print

# Exibiting the attributes of the child classes.

print(f"Motorcycle - Collor: {motorcycle1.collor}, Tag: {motorcycle1.tag}, Number of Wheels: {motorcycle1.number_wheels}")
print(f"Car - Collor: {car1.collor}, Tag: {car1.tag}, Number of Wheels: {car1.number_wheels}")
print(f"Truck - Collor: {truck1.collor}, Tag: {truck1.tag}, Number of Wheels: {truck1.number_wheels}")

#OBS - if you use:
# print(motorcycle1)
# It will print the memory address of the motorcycle1 instance...
# ... because we haven't defined a __str__ method in the Vehicle class.

# This just show the caracteristics if we use:

print(motorcycle1.__dict__)

# super() function
# The "super()" function is used to call a method from the parent class...
# ... from the child class.

# Example of using the super() function in the child class.

class Bus(Vehicle):
    def __init__(self, collor, tag, number_wheels, capacity):
        super().__init__(collor, tag, number_wheels) # The "super()" function is used to call the __init__ method of the parent class...
        self.capacity = capacity

# Creating an instance of the Bus class.
bus1 = Bus("Yellow", "PQR789", 4, 50)

# Calling the start_engine method of the Bus class.
bus1.start_engine()

# Exibiting the attributes of the Bus class.
print(f"Bus - Collor: {bus1.collor}, Tag: {bus1.tag}, Number of Wheels: {bus1.number_wheels}, Capacity: {bus1.capacity}")