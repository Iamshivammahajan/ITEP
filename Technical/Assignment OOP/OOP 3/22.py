from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCard(Payment):
    def pay(self, amount):
        print("Credit Card Payment:", amount)


class UPI(Payment):
    def pay(self, amount):
        print("UPI Payment:", amount)


class Wallet(Payment):
    def pay(self, amount):
        print("Wallet Payment:", amount)


payments = [CreditCard(), UPI(), Wallet()]

for p in payments:
    p.pay(1000)