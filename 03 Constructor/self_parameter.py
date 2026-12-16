"""
Q) What is self parameter??
-> self is a reference parameter. it's point curent object.
-> we assign variables and values in constructor using self parameter.
-> like: self.name = name Or print(self.name).
-> even we acces class variables in constructor using self.

"""

class A:

    # Class Variables
    college = "NIT"

    # Constructor
    def __init__(self,name):
        self.name = name
        roll = 30
        print("College Name: ",self.college)
        print("Name: ",self.name)

        # OR we can print like this
        print("Name: ",name)
        print("Roll: ",roll)

obj = A("Abadoth Ali Khan")

