# Access modifiers using object:

"""
Q) Access modifiers using object.
-> Public modifiers: Accessable using object.
-> Protected modifiers(one underscore _) : Accessable using object.
-> Private modifiers(double underscore __): Not Accessable using object.
"""

# Class:
class A:
    
    # Public Modifiers
    a = 10

    # Protected Modifiers
    _b = 20

    # Private Modifiers
    __c = None

    # Access modifiers in same class.
    print(a,_b,__c)

    # Access modifiers in same class method.
    def sum(self):
        self.__c = self.a + self._b
        print("Access modifiers in same class method..")
        print(self.__c)


# Object:
obj = A()
obj.sum()

# Access modifiers using object.
print("Access modifiers using same class object..")
print(obj.a)
print(obj._b)
# print(obj.__c) : we can't access private modifiers using object.
print("we can't access private modifiers using object.")


