# Abstract Class

# An abstract class is a class that cannot be instantiated and is meant to be subclassed.
# It can contain abstract methods, which are methods that are declared but not implemented in the abstract...
# ... class. Subclasses of the abstract class are required to implement the abstract methods.

# ABC : Abstract Base Class
# @abstractmethod : Decorator to declare a method as abstract

from abc import ABC, abstractmethod # Importing the ABC module to create an abstract class

# Example of an abstract class in Python

class RemoteControl(ABC):

    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

class TVRemoteControl(RemoteControl):

    def turn_on(self):
        print("TV is turned on.")

    def turn_off(self):
        print("TV is turned off.")

# Creating an instance of the TVRemoteControl class

tv_remote = TVRemoteControl()
tv_remote.turn_on()  # Output: TV is turned on.
tv_remote.turn_off() # Output: TV is turned off.

# @property : Decorator to declare a method as a property
# @abstractproperty : Decorator to declare a property as abstract