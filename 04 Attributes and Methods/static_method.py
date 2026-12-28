# Static Method:

"""
Q) What is a Static Method?
-> A static method is a function inside a class that doesn't take 'self' or 'cls' parameter.
-> It uses the @staticmethod decorator and acts like a helper related to the class.

"""

# Class:
class Student:

    # Static method: no 'self' parameter needed
    @staticmethod
    def msg():
        print("Good morning..")

# Calling directly via class (most common)
Student.msg()

# Also works via an object
obj = Student()
obj.msg()
