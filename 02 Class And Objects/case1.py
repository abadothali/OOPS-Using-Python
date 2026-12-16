# CASE 1: Code Run Without Object.

# CLASS -
class A:
    age = 25
    print(age)

# Output : 25

"""
Q) Why code run without object??
-> In Python, a class block is executable. When Python reads the class definition, it runs all top-level code inside it immediately to create the class. Since print(age) is not inside a function (def), it runs right when the class is defined, without needing an object.
"""