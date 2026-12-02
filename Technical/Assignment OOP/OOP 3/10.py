class Ticket:
    def __init__(self, price):
        self.__price = price

    def calculate_price(self, extra):
        return self.__price + extra


class GoldTicket(Ticket):
    def bill(self):
        return self.calculate_price(100)


class PlatinumTicket(Ticket):
    def bill(self):
        return self.calculate_price(200)


class VIPTicket(Ticket):
    def bill(self):
        return self.calculate_price(500)


tickets = [GoldTicket(200), PlatinumTicket(200), VIPTicket(200)]

for t in tickets:
    print("Ticket Price:", t.bill())