# Access data and method using object:

# Class:
class A:

    # Class Variables
    name = "monirul"
    age = 25

    # Constructor
    def __init__(self,course,roll):
        # Instance | Object variables
        self.course = course
        self.roll = roll

    # Method
    def show(self):
        print("Good Morning..")


# Object:
obj = A("MBA",78)

# Access data using object.
print("Name:", obj.name)
print("Age:",obj.age)
print("Course:", obj.course)
print("Roll:",obj.roll)

# Access method using object.
obj.show()