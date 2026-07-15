# Inheritance

# The concept of inheritance allows us to create a new class...
# ... that is a modified version of an existing class.

# The new class is called a child class or subclass...
# ... and the existing class is called a parent class or superclass.

# SYNTAX:

# class A ():
#     # Parent class code

# class B (A):
#     # Child class code

# _________________________________________________________________

# Multiple Inheritance

# In Python, a class can inherit from multiple parent classes. 
# This is called multiple inheritance.

# SYNTAX:

# class A ():
#     # Parent class A code
# class B ():
#     # Parent class B code
# class C (A, B):
#     # Child class C code

# __________________________________________________________________

# You can use this :

def __str__(self):
    return f"{self.__class__.__name__}: {', ' .join([f"{key} = {value}" for key, value in self.__dict__.items()])}"

# This will print the class name and the attributes of the instance when you use "print(instance)".