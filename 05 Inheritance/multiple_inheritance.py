# Multiple Inheritance:

"""
Q) What is multiple inheritance??
-> Multiple inheritance is basically, multiple parent class and only one child class.
-> inherits property and methods, multiple parent class to only one child class.
-> think like: parent1, parent2, parent3 ---> Child class.

"""

# Classes:

# Parent Class 1:
class Frontend:
    # Frontend Property:
    f1 = "HTML"
    f2 = "CSS"
    f3 = "JavaScript"

    def frontend(self):
        print(f"{self.f1} + {self.f2} + {self.f3} = Create Clinte Side..")


# Parent Class 2:
class Backend:
    # Backend Property:
    b1 = "NodeJS"
    b2 = "ExpressJS"

    def backend(self):
        print(f"{self.b1} + {self.b2} = Create Server Side..")

# Parent Class 3:
class Database:
    d1 = "MongoDB"

    def database(self):
        print(f"{self.d1} = Create Database..")


# Child Class:
class Fulstack_website(Frontend,Backend,Database):
    def __init__(self):
        self.frontend()
        self.backend()
        self.database()

        print("Create Full Satck Website..")


# Object:
obj = Fulstack_website()


