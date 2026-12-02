from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class PayPal(Payment):
    def pay(self, amount):
        print("PayPal Payment:", amount)


class Stripe(Payment):
    def pay(self, amount):
        print("Stripe Payment:", amount)


class Razorpay(Payment):
    def pay(self, amount):
        print("Razorpay Payment:", amount)


methods = [PayPal(), Stripe(), Razorpay()]

for p in methods:
    p.pay(1000)