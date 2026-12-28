# Class Attributes:

"""
Q) What is Class attributes?
-> We can change class property using '__class__ ' attributes.
-> Or we can do using class name, like: class_name.attribute = " ".

"""


# Class:
class A:
    name = "Abadoth"
    def show(self):
        print("Parent Class..")
        self.__class__.name = "x"


# Object:
obj = A()
obj.show()
print(obj.name)
print(A.name)

# Or we can change class property using paent class.
A.name = "Monirul"
print(obj.name)

