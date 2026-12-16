# 'Access modifiers' - access using derived class (Child class) object:

"""
Q) 'Access modifiers' - access using derived class (Child class) object.
-> Public : Accessable using derived class object.
-> Protected (one underscore _) : Accessable using derived class object.
-> Private (double underscore __): Not Accessable using derived class object.
"""

# Class:
class A:
    # Public Modifiers
    a = 10
    # Protected Modifiers
    _b = 20
    # Private Modifiers
    __c = 30

# Child Class:
class B(A):
    pass

# Object:
obj = B()
print(obj.a)
print(obj._b)
# Private modifiers not accessable.
# print(obj.__c)

