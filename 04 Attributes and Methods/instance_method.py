# Instance Methods:

"""
Q) What is an Instance Method?
-> An instance method is a function inside a class that belongs to a specific object.
-> It uses 'self' as its first parameter to access or modify that object's unique data.

"""


# Class:
class Msg:
    # Instance Method
    def welcome(self):
        print("Hey welcome..")


# Object:
obj = Msg()
obj.welcome()
