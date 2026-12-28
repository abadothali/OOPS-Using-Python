# Class Method:

"""
Q) What is Class Method??
-> Uses decorator '@classmethod' and 'cls' parameter to access class data.
-> Class method used for access and modifie class property.

"""

# Class:
class Student:
    college_name = "Nit"

    # Class Method
    @classmethod
    def college_name_change(cls):
        cls.college_name = "JIS"


# Object:
s1 = Student()

# Print college name.
print(Student.college_name)

# We can change class attribute using class method. 
s1.college_name_change()
print(Student.college_name)

# We can change class attributes using class name.
Student.college_name = "MAKAUT" 
print(Student.college_name)

# We can't change class attribute using object. it's create anothe college name, instead of change
s1.college_name = "MIT"
print(s1.college_name)


print(Student.college_name)

