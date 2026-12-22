# Encapsulations:

"""
Q) What is Encapsulations??
-> Basically Encapsulations means, combined data and methods in a single unit.
-> Python provides access to all the variables and methods globally.
-> By using encapsulations, we can restrict the variables and methods access globally, by makinng it Protected or private.
-> Protected: Single underscore(_) set before variables and methods.
-> Private: Double underscore(__) set before variables and method.

"""


# Class:
class A:

    # Protected
    _a = 10

    # Private
    __b = 20

    def calculate(self):
        print("Sum:",self._a + self.__b)


# Object:
obj = A()
obj.calculate()

# We can access protected variables outside of class.
print("Outside of Class:",obj._a)

# We can't access private variables outside of class.
# print("Outside of class: ",obj.__b)
