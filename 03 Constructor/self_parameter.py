# Self Parameter:

"""
Q) What is self parameter??
-> self is a reference parameter. it's point curent object.
-> we assign variables and values in constructor using self parameter.
-> like: self.name = name Or print(self.name).
-> even we acces class variables in constructor using self.

"""


# Class:
class A:

    # Class Variables
    college = "NIT"

    # Constructor
    def __init__(self,name):
        # Object variables
        self.name = name
        roll = 30
        print("College Name: ",self.college)
        print("Name: ",self.name)

        # OR we can print role and name like this, becuse name and role are local variabes.
        print("Name: ",name)
        print("Roll: ",roll)

        # we can't - it's throws an error.
        # print("college name:",college)

        # here need self parameter.
        print("College Name:",self.college)


# Object:
obj = A("Abadoth Ali Khan")

