# Class Variables and Instance Variables

# The class variable is shared by all instances of the class. 
# It is defined within the class but outside any instance methods.

# The instance variable is unique to each instance of the class. 
# It is defined within the class but typically initialized in the __init__ method.

class Student:
    # Class variable
    school_name = "ABC High School"

    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} years old, attends {Student.school_name}"
    
# Creating instances of the Student class
student1 = Student("Alice", 15)
student2 = Student("Bob", 16)

# Accessing class variable
print(student1)  # Output: Alice, 15 years old, attends ABC High School
print(student2)  # Output: Bob, 16 years old, attends ABC High School

# Modifying the class variable
Student.school_name = "XYZ High School"

print(student1)  # Output: Alice, 15 years old, attends XYZ High School
print(student2)  # Output: Bob, 16 years old, attends XYZ High School

# Modifying instance variable
student1.name = "Charlie"
print(student1)  # Output: Charlie, 15 years old, attends XYZ High School
print(student2)  # Output: Bob, 16 years old, attends XYZ High School