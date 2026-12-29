# Method Overloading:

"""
Q) What is method overloading??
-> When ever class contains more than one method, with same name and different types of parameter it's called method overloading.

"""

# Class:
class A:
    def show(self):
        print("Welcom..")

    def show(self,first_name = ""):
        print("Welcome:",first_name)

    def show(self,first_name,sur_name):
        print("Welcome:",first_name,sur_name)

# Object:
obj = A()
obj.show("monirul","khan")

"""
NOTE: Python does not support method overloading.
"""



