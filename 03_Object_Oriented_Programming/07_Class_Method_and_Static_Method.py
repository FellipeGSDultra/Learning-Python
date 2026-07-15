# Class Method and Static Method

# A class method is a method that is bound to the class and not the instance of the class.
# It can modify the class state that applies across all instances of the class.

# A static method is a method that does not receive an implicit first argument (like self or cls).
# It is defined using the @staticmethod decorator and cannot modify the class state.

# When to use class methods:
# - When you need to access or modify class variables.
# - When you want to create factory methods that return an instance of the class.

# When to use static methods:
# - When you want to create utility functions that perform a task in isolation.

# Example of class method and static method in the Student class

class Student:
    school_name = "ABC High School"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod # The class method is like the alternative constructor.
    def change_school_name(cls, new_name):
        cls.school_name = new_name

    @staticmethod
    def is_teenager(age):
        return 13 <= age <= 19