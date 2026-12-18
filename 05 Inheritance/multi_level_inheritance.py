# MULTI-LEVEL INHERITANCE:

"""
Q) What is multi-level inheritance??
-> Multi-level inheritance is a chain of inheritance.
-> Where a child class inherits from a parent class, and then another child class inherits from that child class.
-> like: Grand_Father -> Father -> Son.

"""

# Parent Class:
class Grand_Father:
    # Grand Father Property:
    land = "20 Ekar Land.."
    money = 10000

    def property_of_gf(self):
        print("Grand Father Property: ")
        print(self.land)
        print(self.money)


# Child Class 1:
class Father(Grand_Father):
    # Father Property: Grand Father property + his property
    saving = 200000

    def property_of_father(self):
        rupes = self.saving + self.money
        land = self.land

        print("Father Property: ")
        print(rupes)
        print(land)


# Child Class 2:
class Son(Father):
    # Son property: grand father + father + his property
    pocket_money = 5000

    def property_of_son(self):
        total_money = self.saving + self.money + self.pocket_money
        total_lands = self.land

        print("Son Property: ")
        print(total_lands)
        print(total_money)

# Object:
obj = Son()

# Grand Father Property:
obj.property_of_gf()

# Father Property:
obj.property_of_father()

# Son Property:
obj.property_of_son()



