# Methods:

"""
Q) What is a Method?
-> A function defined inside a class is known as a method.

Q) Types of Methods:
-> Instance method  (Uses 'self' parameter to access object data)
-> Class method     (Uses decorator '@classmethod' and 'cls' parameter to access class data)
-> Static method    (Uses decorator '@staticmethod'; works like a regular function inside a class)

"""


class Msg:
    # Instance Method
    def welcome(self):
        print("Hey welcome..")

obj = Msg()
obj.welcome()


