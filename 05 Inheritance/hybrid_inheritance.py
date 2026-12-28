# Hybrid Inheritance:

"""
Q) What is Hybrid Inheritance??
-> When two or more types of inheritance are combined, it is called hybrid inheritance.

"""

# Class:
class Father:
    def show1(self):
        print("Father class")


class Mother:
    def show2(self):
        print("Mother class")


class Son(Father, Mother):
    def show3(self):
        print("Son class")


class Grandson(Son):
    def show4(self):
        print("Grandson class")



# Object:
obj = Grandson()

obj.show1()
obj.show2()
obj.show3()
obj.show4()