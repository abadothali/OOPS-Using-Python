# Access data and method, using class name. without creating object.

# Class:
class A:
    name = "Abadoth Ali Khan"
    age = 25

    def info(course,roll):
        print("informations..")
        print(course,roll)

# Access data using class name, without object.
print(A.name)
print(A.age)

# Access method using class name, without object.
A.info("BCA",30601222005)

