# EXAMPLE

# Multiple Inheritance

# In this example, we have a parent class "Animal",
# The child class "Mammal" and other child class "Bird".
# And the child class "Dog", "Cat" and "Bat".
# Bath is a mammal and a bird.

# 1. Crete the parent class "Animal".

class Animal:
    def __init__(self, number_legs):
        self.number_legs = number_legs

    def __str__(self):
        return f"{self.__class__.__name__}: {', ' .join([f"{key} = {value}" for key, value in self.__dict__.items()])}"

# 2. Create the child classes "Mammal" and "Bird".
# Here we use the "super()" function to call the __init__ method of the parent class "Animal"...
# ... and we use the --> **kwargs <-- to pass the arguments to the parent class.
class Mammal(Animal):
    def __init__(self, fur_color, **kw):
        super().__init__(**kw)
        self.fur_color = fur_color

class Bird(Animal):
    def __init__(self, nozzle_color, **kw):
        super().__init__(**kw)
        self.nozzle_color = nozzle_color

class Dog(Mammal):
    pass

class Bat(Mammal, Bird):
    pass

# Creating instances of the child classes.

# The "**kwargs" makes writing easier, but when you create an instance...
# ... you need to pass the arguments in the correct order.

dog1 = Dog(fur_color="Brown", number_legs=4)
bat1 = Bat(nozzle_color="Black", number_legs=2, fur_color="Black")

print(dog1)
print(bat1)