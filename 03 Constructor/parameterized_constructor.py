# PARAMETERIZED CONSTRUCTOR:

"""
Q) What is Parameterized Constructor??
-> Parameterized constructor acept arguments along with self.
"""

class A:

    # Class Variables -
    college = "NIT"

    # Constructor -
    def __init__(self,name,roll):
        print(name)
        print(roll)
        print(self.college)

    def msg(self):
        print("Good Morning..")

obj = A("Abadoth",30601222005)
obj.msg()


