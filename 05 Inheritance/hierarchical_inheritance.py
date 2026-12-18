# Hierarchical Inheritance:

"""
Q) What is Hierarchical inheritance??
-> Multiple child classes inherit from a single parent class.
-> Think like: Father ---> Son1, Son2 and so on..

"""

# Parent Class:
class Father:
    first_name = "Nazrul"
    sur_name = "Khan"

    def full_name(self):
        print(f"Father Full Name Is: {self.first_name} {self.sur_name}..")


# First Child Class:
class Son1(Father):
    son1_first_name = "Abadoth"

    def son1_full_name(self):
        print(f"First Son's Full Name IS: {self.son1_first_name} {self.sur_name}")


# Second Child Class:
class Son2(Father):
    son2_first_name = "Abul"

    def son2_full_name(self):
        print(f"Second Son's Full Name IS: {self.son2_first_name} {self.sur_name}")


# Object:

# For First Son:
s1 = Son1()
s1.full_name()
s1.son1_full_name()

# Second Son:
s2 = Son2()
s2.full_name()
s2.son2_full_name()
