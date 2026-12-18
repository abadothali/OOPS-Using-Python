# Abstract Class:

"""
Q) What is Abstract Class??
-> Abstract class is a class, that containt one or more abstract method.
-> Object can not be create of an abstract class.
-> Python provide predefined 'abc' module to work with abstraction.

# NOTE:
-> We use '@abstractmethod' decorator to define abstract method.
-> When we use '@abstractmethod' decorator in any method, that method become a abstractmethod.
-> And when a method become a abstractmethod, that class also become a abstract class, where class that method belong.
-> And we can not create an object for this class.
-> If we try create an object of an abstract class, it's give a TypeError. 

"""


# Class:
from abc import ABC, abstractmethod

# Here inherit 'ABC' Class to Child Class Car.
class Car(ABC):
    def wheel(self):
        print("Every car has four wheel..")

    @abstractmethod
    def speed(self):
        pass

# Another Class:
class Maruti(Car):
    def speed(self):
        print("Speed 100 KM/H")

# Another Class:
class Suzuki(Maruti):
    def speed(self):
        print("Speed 70 KM/H")


# Object Car Class:
# obj = Car()
# obj.wheel()
# We can not create an object of an abstract class.
# if we try, output: TypeError: Can't instantiate abstract class Car without an implementation for abstract method 'speed'.

# Object 1:
obj1 = Maruti()
obj1.wheel()
obj1.speed()

# Object 2:
obj2 = Suzuki()
obj2.wheel()
obj2.speed()

