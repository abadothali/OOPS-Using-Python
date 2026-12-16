# CLASS AND OBJECT:

"""
Q) What is Class??
-> Class is a collections of property and methods.
-> Basically class is a blueprint of an object.
-> Or we can say it, class is a logical entity of an object.
-> No memory create for class.

Q) What is Object??
-> Object is an instance of a class.
-> Object is a real world entity of a class.
-> Only memory create for object.

"""


# Class -
class Student:

    def __init__(self, name):
        self.name = name
        print("Adding new student in database..")

# Object -
s1 = Student("Abadoth Ali Khan")
print(s1.name)

