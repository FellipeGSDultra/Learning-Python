# Builders and Destroyers

# Builders are methods that create an object.
# Destroyers are methods that destroy an object.

# In Python, the __init__ method is a builder...
# ... And the __del__ method is a destroyer.

# Example of a builder and destroyer in a class.

class Dog:
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age
        print(f"{self.name}, a {self.breed}, is {self.age} years old and has been created.")

    def __del__(self):
        print(f"{self.name} has been destroyed.")

# Creating an instance of the Dog class.

dog1 = Dog("Buddy", "Golden Retriever", 3)

# Deleting the instance of the Dog class.

del dog1