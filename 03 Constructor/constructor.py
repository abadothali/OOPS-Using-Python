# CONSTRUCTOR:

"""
Q) What is Constructor??
-> A constructor is a special type of method inside a class.
-> It's create automatically, when we create a class.
-> and it's called automatically, when we create a new object.
-> It always takes a parameter that is 'self'.

Q) What is the purpose of constructor??
-> The main puropse of constructor is to create and initilized the object.

Q) Example of constructor:
-> class A:
    # Code..

    obj = A() # 'A()' is constructor

-> Here 'A()' is a Constructor.
-> Without 'A()' we can't create and initilized object.

Q) Types of Constructor??
-> Default Constructor
-> Parameterized Constructor

Q) What is Default Constructor??
-> Default constructor are also known as 'Empty constructor'.
-> It's does not take any parameters, except 'self' parameter.
-> It's takes only 'self' parameter.
-> When we not define any constructor in class, compiler create automatically default constructor.
-> It's called automaticaly, when object create.

Q) What is Parameterized Constructor??
-> Parameterized constructor acept arguments along with self.

Q) What is self??
-> self is a reference parameters, which point curent object.
-> we assign variables and values in constructor using self parameter.
-> like: self.name = name Or print(self.name).
-> even we acces class variables in constructor using self.

"""

# Class -
class Student:

    # Constructor
    def __init__(self, name, course):
        self.name = name
        self.course = course


# Object -
s1 = Student("Abadoth Ali Khan","BCA")
print(s1.name)
print(s1.course)

