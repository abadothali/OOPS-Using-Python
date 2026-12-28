# SIMPLE INHERITANCE:
"""

Q) What is simple inheritance??
-> Simple inheritance is nothing but which containt only one parent class and only one child class.
-> Access parent class property and methods in child class.
-> Think like: Father ---> Son1.

"""

# Class:
class Car:
    # Car Property:
    def engin(self):
        print("Having a engin..")

    def whils(self):
        print("Having 4 whils..")

class BMW(Car):
    # access Propery:
    def car_property(self):
        self.engin()
        self.whils()

    # bmw property:
    def brand(self):
        print("BMW")

    def color(self):
        print("Blue")



# Object:
bmw = BMW()
bmw.car_property()
bmw.brand()
bmw.color()
