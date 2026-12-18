# Access modifiers using derived class (Child class):

"""
Q) Access modifiers using derived class (Child class).
-> Public : Accessable using derived class.
-> Protected (one underscore _) : Accessable using derived class.
-> Private (double underscore __): Not Accessable using derived class.

"""

# Parent Class:
class A:
    # Public Modifiers
    a = 10

    # Protected Modifiers
    _b = 20

    # Private Modifiers
    __c = 30

# Derived Class (Child Class):
class B(A):
    def show(self):
        print(self.a)
        print(self._b)

        # We can't access private modifiers using derived class.
        # print(self.__c) 

# Object:
obj = B()
obj.show()
