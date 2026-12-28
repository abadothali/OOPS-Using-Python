# Super Method:

"""
Q) What is Super Method?
-> super() is a built-in function in Python that allows a child class to access methods and constructors of its parent class.

-> In simple words: super() helps us call the parent class's methods from inside the child class without directly mentioning the parent class name.

Q) Why do we use super()?
-> We mainly use super() for:
1. Calling the parent class method.
2. Calling the parent class constructor (__init__()).
3. Reusing parent class functionality.
4. Supporting multiple inheritance through Method Resolution Order (MRO).

"""


# Example of super() with method overriding:
class Father:
    def name(self):
        print("Father Name: Nazrul Islam Khan")


# Child Class
class Son(Father):
    def name(self):

        # Access Parent class method:
        super().name()
        print("Son Name: Abadoth Ali Khan")


# Object
obj = Son()
obj.name()



# super() with constructor (init) :
class Father:
    def __init__(self):
        print("Father constructor called")


class Son(Father):
    def __init__(self):

        # It's called parent class constructor.
        super().__init__()
        print("Son constructor called")


obj = Son()



# Real-life example with parameters:
class Father:
    def __init__(self, father_name):
        self.father_name = father_name


class Son(Father):
    def __init__(self, father_name, son_name, age):
        super().__init__(father_name)

        self.son_name = son_name
        self.age = age

    def display(self):
        print("Father:", self.father_name)
        print("Son:", self.son_name)
        print("Age:", self.age)


obj = Son("Nazrul Islam Khan", "Abadoth Ali Khan", 25)

obj.display()



