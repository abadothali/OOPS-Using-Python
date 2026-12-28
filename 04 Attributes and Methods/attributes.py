# Attributes:

"""
Q) What is Attributes??
-> Basically attributes are variables that belong to a class or an object.
-> Used to store data and characteristic.

Q) Types of Attributes??
-> Two types 
-> Class attributes : it's shared by all.
-> Object (instance) attributes : different object to object.

"""


# Class:
class student:

    # Class Attributes - it's shared by all -
    course = "Cyber Security"


    # Constructor
    def __init__(self,name):
        # instance (object) attributes -
        self.name = name

    # Method
    def info(self):
        print(f"Hey {self.name} your role is {self.course}..")


# Object:
s1 = student("monirul")
s1.info()

