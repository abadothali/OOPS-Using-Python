# Access modifiers:

"""
Q) What is Access Modifiers??
-> Access modifiers are used to set the limit of members accessibility.

Q) Types of Access Modifiers??
-> Public modifiers
-> Protected modifiers(one underscore _)
-> Private modifiers(double underscore __)

"""


# Class:
class A:
    
    # Public Modifiers
    a = 10

    # Protected Modifiers
    _b = 20

    # Private Modifiers
    __c = None

    # Access in same class: All accessable
    print("Access in same class..")
    print(a,_b,__c)

    # Access in same class method: All accessable
    def sum(self):
        print("Access in same class method..")
        print(self.a)
        print(self._b)
        print(self.__c)

        self.__c = self.a + self._b
        print("Additions: ",self.__c)


# Object:
obj = A()
obj.sum()

