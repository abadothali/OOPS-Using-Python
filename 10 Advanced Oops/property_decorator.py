# @property decorator:

"""
Q) What is @property decorator?
-> We use the @property decorator on a method in a class so we can access it like an attribute (without parentheses).

"""

# Example:
class Student:
    def __init__(self, math, phy, che):
        self.math = math
        self.phy = phy
        self.che = che

    @property
    def percentage(self):
        return str((self.math + self.phy + self.che) / 3) + "%"

# Object:
obj = Student(90, 88, 92)
print("Percentage =", obj.percentage)  # No parentheses () needed!

# After changing math marks:
obj.math = 40
print("After changing math marks:")
print("Percentage =", obj.percentage)  # Automatically recalculates!



