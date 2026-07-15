# Polymorphism

# What is Polymorphism?
# Polymorphism is a fundamental concept in object-oriented programming...
# ... that allows objects of different classes to be treated as objects of...
# ... a common superclass. 
# It enables a single interface to represent different underlying forms (data types). 
# In Python, polymorphism is achieved through method overriding and duck typing.

# Polymorphism with Inheritance

# This is an example of polymorphism using inheritance. 
# We have a base class called "Animal" and two derived classes called "Dog" and "Cat". 
# Each class has a method called "speak" that behaves differently based on the...
# type of animal.

class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"
    
# Now we can create instances of Dog and Cat and call the speak method on them.

dog = Dog()
cat = Cat()
print(dog.speak())  # Output: Woof!
print(cat.speak())  # Output: Meow!