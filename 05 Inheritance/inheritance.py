# INHERITANCE:

"""
Q) What is inheritance??
-> Inheritance is a process, where child class access parents class property and methods.
-> Think like Father ---> Son.

Q) Types of inheritance??
-> Simple inheritance.
-> Multi-level inheritance.
-> Multiple inheritance.
-> Hierarchical Inheritance.
-> Hybrid Inheritance.

"""


# EXAMPLE OF INHERITANCE:

# Class:
class Father:
    # Property of father:
    land = "Having A 50 Ekar lands.."

class Son(Father):
    # Property of son: his property + his father property
    money = 20000

    def property_of_son(self):
        lands = self.land
        money = self.money

        print("Property Of Son..")
        print(lands)
        print("Having Money:",money)


# Object:
s = Son()
s.property_of_son()

