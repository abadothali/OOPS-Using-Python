# Method Overriding:

"""
Q) What is method overriding?
-> When a child class defines a method with the same name as a method in its parent class, it is called method overriding.

"""

# Parent Class:
class Father:
    def name(self):
        print("Father Name: Nazrul Islam Khan")

# Child Class:
class Son(Father):
    def name(self):
        print("Son Name: Abadoth Ali Khan")

# Object:
obj = Son()

# Method overriding..
obj.name()




