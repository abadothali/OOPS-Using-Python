# DEFAULT CONSTRUCTOR:

"""
Q) What is Default Constructor??
-> Default constructor are also known as 'Empty constructor'.
-> It's does not take any parameters, except 'self' parameter.
-> It's takes only 'self' parameter.
-> When we not define any constructor in class, compiler create automatically default constructor.
-> It's called automaticaly, when object create.
"""

# Example 1 Of Default Constructor:

class A:
    def __init__(self):
        pass

obj = A()

# Example 2 Of Default Constructor:

class A:

    # Class Variables -
    name = "monirul"
    def __init__(self):
        print("Wellcome:",self.name)

obj = A()

