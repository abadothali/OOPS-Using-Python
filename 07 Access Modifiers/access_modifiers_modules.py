# 'Access modifiers' - access using modules:

"""
Q) 'Access modifiers' access using modules.
-> Public : Accessable using modules.
-> Protected (one underscore _) : Accessable using modules.
-> Private (double underscore __): Not Accessable using modules.
"""

# Class:
class A:
    # Public Modifiers
    a = 10
    # Protected Modifiers
    _b = 20
    # Private Modifiers
    __c = 30

# Another Class:
class B:
    print(A.a)
    print(A._b)
    # print(A.__c) # Not Accessable

# Object:
obj = B()
