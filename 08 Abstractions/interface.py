# Interface:
from abc import ABC, abstractmethod

# Step 1: Create an Interface
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# Step 2: Implement the Interface
class GooglePay(Payment):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Google Pay")


class CreditCard(Payment):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class Cash(Payment):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash")


# Step 3: Create objects
payment1 = GooglePay()
payment2 = CreditCard()
payment3 = Cash()


# Step 4: Make payments
payment1.pay(500)
payment2.pay(1000)
payment3.pay(200)
